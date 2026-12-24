"""PDF -> markdown via docling (layout-aware), for the external + local measure docs.

docling is expensive (layout models, seconds per page), so conversions are cached by
content sha256 under .cache/pdf_md/ — rebuilds are then instant and the cache key is
provenance-sound (same bytes -> same markdown). One Document is produced per physical
PDF; when several measures cite the same file (mirror URLs, shared package docs) their
identities are aggregated into that one Document's extra metadata.

The cache stores one directory per PDF (keyed by sha256) containing the markdown, any images
docling extracted from embedded figures, and a pipeline.json recording the conversion options
that produced it. Old single-file caches, and caches whose options no longer match, are
detected and re-converted automatically on the next build.

Only a conversion docling finished cleanly is cached. docling returns a document even when
some pages failed to convert, so its status and error list are checked first and anything
short of a clean success raises (see _require_complete).
"""

from __future__ import annotations

import json
import re
import shutil
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path, PureWindowsPath

from ..normalize import Document, collapse_blank_lines, first_heading
from ..paths import PROJECT_ROOT

PDF_CACHE = PROJECT_ROOT / ".cache" / "pdf_md"
CACHE_MD_NAME = "document.md"
CACHE_IMG_DIR = "images"
CACHE_OPTS_NAME = "pipeline.json"
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)  # docling emits <!-- image --> placeholders
_MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
_UNSAFE_REF_RE = re.compile(r"[^A-Za-z0-9._-]+")  # chars needing escaping in a link target

_converter = None  # docling DocumentConverter is costly to build; make one and reuse it
_fingerprint: dict | None = None  # memoized: importing docling's options module isn't free

# docling's TableFormer mode for the PDFs being converted. A measures source picks it in the
# registry (`pdf_table_mode`); load_pdf_docs sets it for its batch. It is part of the cache
# fingerprint, so a PDF converted under one mode is re-converted if asked for under the other,
# and one product's cache is untouched by another product's choice (different PDFs, different
# cache dirs).
TABLE_MODES = ("fast", "accurate")
_table_mode = "fast"


def _set_table_mode(mode: str) -> None:
    """Switch the table mode, dropping the converter and fingerprint built for the old one."""
    global _table_mode, _converter, _fingerprint
    if mode not in TABLE_MODES:
        raise ValueError(f"pdf table mode must be one of {TABLE_MODES}, got {mode!r}")
    if mode != _table_mode:
        _table_mode, _converter, _fingerprint = mode, None, None


@dataclass
class PdfSpec:
    source_path: str  # provenance anchor: raw- or repo-relative path of the PDF
    abs_path: Path  # where the bytes live on disk
    sha256: str  # cache key
    title: str | None = None  # preferred title (measure doc name); falls back to heading/stem
    extra: dict = field(default_factory=dict)  # measure identity folded into chunk metadata


def _pipeline_options():
    """The docling conversion options. Cheap to build — no models load until conversion.

    Most of these tables are drawn text and come through fine. A minority in the measure PDFs
    are rasterized regions with an empty text layer; OCR does read them, but on inspection it
    mis-associates merged cells (collapsing min/max capacity columns, shifting Notes onto the
    wrong energy-code row), which trades a visible gap for plausible wrong numbers. Those are
    recovered by hand-authored overlays instead (see overlay.py), so OCR stays off.
    """
    from docling.datamodel.pipeline_options import (
        AcceleratorOptions,
        PdfPipelineOptions,
        TableFormerMode,
    )

    # These measure docs are born-digital NREL reports with a real text layer, so OCR
    # (RapidOCR on CPU) is pure cost — it drove conversion to minutes/PDF. Disable it but
    # keep the layout + table-structure models, which are the point of a layout-aware reader.
    # TableFormer FAST (vs ACCURATE) and more CPU threads keep the one-time cache warm to
    # tens of minutes instead of hours; tables still get real structure, just less refinement.
    # FAST is the default; a source whose priority is cell structure over warm-up time sets
    # `pdf_table_mode: accurate` in the registry (ResStock from its first build; ComStock from
    # the build after -v3).
    opts = PdfPipelineOptions()
    opts.do_ocr = False
    opts.do_table_structure = True
    opts.table_structure_options.mode = (
        TableFormerMode.ACCURATE if _table_mode == "accurate" else TableFormerMode.FAST
    )
    opts.table_structure_options.do_cell_matching = True
    opts.accelerator_options = AcceleratorOptions(num_threads=12)
    # Without this docling only emits <!-- image --> placeholders; the figure bitmaps
    # are needed so the "as shown in Figure N" prose isn't left pointing at nothing.
    opts.generate_picture_images = True
    return opts


def _pipeline_fingerprint() -> dict:
    """The output-affecting conversion options, as stored in each cache dir's pipeline.json.

    The cache is keyed by PDF content hash, which alone is *not* enough: editing an option
    here would leave every already-cached PDF untouched, so the change would silently apply
    to nothing. Recording the options next to the output closes that: a cache dir whose
    fingerprint differs from the current one is re-converted, and only the PDFs actually
    affected pay for it.

    Deliberately excluded:
      * `num_threads` — a speed knob; it does not change the markdown.
      * the docling version — a patch bump would invalidate all 53 caches at once (hours of
        CPU). Tool versions are already recorded per release in manifest._tooling(), so a
        version change is visible in the manifest diff and re-converting is a decision
        someone makes, not a surprise. An options edit had no such trace, which is the gap
        this file closes.
    """
    global _fingerprint
    if _fingerprint is None:
        opts = _pipeline_options()
        tbl = opts.table_structure_options
        _fingerprint = {
            "do_ocr": bool(opts.do_ocr),
            "do_table_structure": bool(opts.do_table_structure),
            "table_mode": str(getattr(tbl.mode, "value", tbl.mode)),
            "do_cell_matching": bool(tbl.do_cell_matching),
            "generate_picture_images": bool(opts.generate_picture_images),
            # Not a docling option but a step of ours that changes the markdown the same
            # way one would (see _detach_footnotes), so it is recorded with them: a cache
            # built before it lacks the key and is re-converted.
            "table_footnotes": "in_body",
            # Likewise ours (see _keep_line_end_hyphens).
            "line_end_hyphens": "kept_between_words",
        }
    return _fingerprint


def _read_fingerprint(cached: Path) -> dict | None:
    """The options a cache dir was built with; None if unreadable or not a mapping.

    Callers distinguish *absent* (a pre-fingerprint cache, adoptable) from *unreadable* by
    testing the file's existence — a corrupt record proves nothing about how the markdown
    next to it was produced, so it must not be treated as agreement.
    """
    try:
        data = json.loads((cached / CACHE_OPTS_NAME).read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        return None
    return data if isinstance(data, dict) else None


def _write_fingerprint(cached: Path) -> None:
    (cached / CACHE_OPTS_NAME).write_text(
        json.dumps(_pipeline_fingerprint(), indent=2, sort_keys=True),
        encoding="utf-8",
        newline="\n",
    )


_HYPHEN_MARK = ""  # private-use character standing in for a line-end hyphen
_WORDS_RE = re.compile(r"\b[\w]+\b")


def _keep_line_end_hyphens(sanitize):
    """Wrap docling's line joiner so a hyphen at a line end stays in the text.

    docling joins the lines of a paragraph, heading or caption with a space, except that a
    line ending in '-' between two words is joined to the next with neither the space nor
    the hyphen. That suits a word split at a syllable and is wrong for a word spelled with
    the hyphen that merely broke there: 'Post-' / 'Retrofit' came out 'PostRetrofit', and a
    URL broken after a hyphen lost it and stopped resolving. Counted over the 28 ResStock
    measure reports (scripts/count_line_end_hyphens.py), 311 hyphens were lost this way and
    not one line-end hyphen in running text was a syllable break; the reports are typeset
    without automatic hyphenation. ComStock's count says the same (543 lost, none a
    syllable break). So the hyphen is always kept.

    The joiner also normalizes quotes and ligatures, which should keep following docling.
    So this does not copy it: each line-end hyphen is swapped for a private-use mark, the
    original joiner then sees an ordinary line and adds its space, and mark-plus-space is
    turned back into the hyphen. 'word -' at a line end (a spaced dash) keeps its space.
    """

    def joined(self, lines):
        lines = list(lines)
        for i, line in enumerate(lines[:-1]):
            # Exactly docling's own test for dropping the hyphen: a word on each side.
            # Anything else it already leaves alone (a dash that is a text cell of its own,
            # as an en dash between two numbers is), and so does this.
            if line.endswith("-"):
                before, after = _WORDS_RE.findall(line), _WORDS_RE.findall(lines[i + 1])
                if before and after and before[-1].isalnum() and after[0].isalnum():
                    lines[i] = line[:-1] + _HYPHEN_MARK
        text = sanitize(self, lines)
        text = text.replace(f" {_HYPHEN_MARK} ", " - ")
        return text.replace(f"{_HYPHEN_MARK} ", "-").replace(_HYPHEN_MARK, "-")

    joined._keeps_line_end_hyphens = True
    return joined


def _patch_line_joiner() -> None:
    """Install _keep_line_end_hyphens on docling's page assembler, once."""
    from docling.models.stages.page_assemble.page_assemble_model import PageAssembleModel

    if not getattr(PageAssembleModel.sanitize_text, "_keeps_line_end_hyphens", False):
        PageAssembleModel.sanitize_text = _keep_line_end_hyphens(PageAssembleModel.sanitize_text)


def _get_converter():
    global _converter
    if _converter is None:
        from docling.datamodel.base_models import InputFormat
        from docling.document_converter import DocumentConverter, PdfFormatOption

        _patch_line_joiner()
        _converter = DocumentConverter(
            format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=_pipeline_options())}
        )
    return _converter


def _relativize_image_refs(md: str, img_dir: Path) -> str:
    """Rewrite docling's absolute image paths to `images/<file>` refs.

    save_as_markdown emits the artifacts_dir as an absolute path, which would bake this
    machine's temp directory into the cached markdown. Matching on the basename keeps the
    cache portable and independent of where the conversion happened to run.
    """

    def repl(m: re.Match) -> str:
        name = PureWindowsPath(m.group(2)).name  # handles both / and \ separators
        if name and (img_dir / name).is_file():
            return f"![{m.group(1)}]({CACHE_IMG_DIR}/{name})"
        return m.group(0)

    return _MD_IMAGE_RE.sub(repl, md)


def _detach_footnotes(document) -> int:
    """Stop docling's markdown export from dropping footnotes it attached to a table or figure.

    When a page footnote sits under a table (or a figure), docling's layout step records it
    as that table's footnote. The markdown serializer writes a table's caption but not its
    footnotes, and it also skips them in the body because the table "owns" them, so the text
    is in the converted document and in neither place in the markdown. Nothing reports it.
    In the ResStock measure reports that lost the rating conditions behind 95036's COP and
    EER tables, among others.

    Clearing the reference leaves the footnote where it already is in reading order, an
    ordinary body item just below the table, and the export then writes it as a paragraph.
    Returns how many footnotes were released.
    """
    released = 0
    for item in [*document.tables, *document.pictures]:
        if getattr(item, "footnotes", None):
            released += len(item.footnotes)
            item.footnotes = []
    return released


class IncompleteConversionError(RuntimeError):
    """docling returned a document for a PDF it did not convert cleanly from end to end."""


_MAX_ERRORS_SHOWN = 8  # a timeout can fail every remaining page; the page list stays whole


def _describe_error(error) -> str:
    """One docling ErrorItem as 'page 13: std::bad_alloc (model/preprocess)'.

    Read with getattr so a renamed field in a later docling costs detail in the message,
    never the refusal itself.
    """
    page = getattr(error, "page_no", None)
    component = getattr(error, "component_type", None)
    origin = "/".join(
        str(part)
        for part in (getattr(component, "value", component), getattr(error, "module_name", None))
        if part
    )
    text = " ".join(str(getattr(error, "error_message", "") or error).split())[:200]
    where = f"page {page}" if page is not None else "document"
    return f"{where}: {text}" + (f" ({origin})" if origin else "")


def _require_complete(result, abs_path: Path) -> None:
    """Raise unless docling finished the whole PDF: status SUCCESS and no recorded error.

    `convert` raises on its own only when it has no document to give. When single pages
    fail it still returns one, built from the pages that worked, with the status
    PARTIAL_SUCCESS and an ErrorItem per failed page; the only other trace is a line in the
    log. Saved, that markdown reads like the whole report and would be cached as it, so
    every later build would publish a report that is short by those pages. It happened on
    2026-12-23: two converters running at once ran out of memory (std::bad_alloc) on a few
    pages of three ComStock measure reports, and only the log and a word count against an
    older cache gave it away. Raising here means nothing is cached (see _cache_dir_for) and
    the build names the PDF, its status and the pages (see load_pdf_docs).

    An error list beside a SUCCESS status is refused as well: docling records an error for
    something it could not do, and which of those cost text is not this module's to guess.
    """
    from docling.datamodel.base_models import ConversionStatus

    errors = list(getattr(result, "errors", None) or [])
    if result.status == ConversionStatus.SUCCESS and not errors:
        return

    status = getattr(result.status, "value", result.status)
    pages = sorted({p for p in (getattr(e, "page_no", None) for e in errors) if p is not None})
    if not errors:
        summary = "no errors listed"
    elif pages:
        summary = f"{len(errors)} error(s), page(s) {', '.join(map(str, pages))}"
    else:
        summary = f"{len(errors)} error(s), no page numbers given"
    details = "; ".join(_describe_error(e) for e in errors[:_MAX_ERRORS_SHOWN])
    if len(errors) > _MAX_ERRORS_SHOWN:
        details += f"; and {len(errors) - _MAX_ERRORS_SHOWN} more"
    raise IncompleteConversionError(
        f"incomplete conversion of {abs_path.name}: status {status}, {summary}"
        + (f" -- {details}" if details else "")
    )


def _convert_into(abs_path: Path, dest: Path) -> None:
    """Convert one PDF into dest/document.md plus dest/images/ for embedded figures.

    docling's save_as_markdown writes the image files itself and points the markdown at
    them; the refs are then relativized so the cache stays portable.

    Raises IncompleteConversionError, before anything is written, when docling did not
    finish the PDF cleanly (see _require_complete).
    """
    from docling_core.types.doc import ImageRefMode

    result = _get_converter().convert(str(abs_path))
    _require_complete(result, abs_path)
    _detach_footnotes(result.document)
    dest.mkdir(parents=True, exist_ok=True)
    md_path = dest / CACHE_MD_NAME
    result.document.save_as_markdown(
        md_path,
        image_mode=ImageRefMode.REFERENCED,
        artifacts_dir=dest / CACHE_IMG_DIR,
    )
    md = md_path.read_text(encoding="utf-8")
    md_path.write_text(_relativize_image_refs(md, dest / CACHE_IMG_DIR), encoding="utf-8")
    _write_fingerprint(dest)


def _promote(staging: Path, cached: Path) -> None:
    """Rename a finished staging dir into its cache slot, retrying a denied rename.

    Renaming a directory on Windows needs exclusive access to it, and something outside this
    process (an on-access scanner, an indexer) can still be holding the just-written files
    open — measured here at a few percent of attempts, and it clears within milliseconds.
    Letting that propagate would throw away a conversion that took minutes and report the
    PDF as a tracked gap, so a bounded retry is worth the four lines.
    """
    for delay in (0.05, 0.2, 0.5, None):
        try:
            staging.replace(cached)
            return
        except PermissionError:
            if delay is None:
                raise
            time.sleep(delay)


def _cache_dir_for(spec: PdfSpec) -> Path:
    """Return the cache directory for this PDF, converting if not already cached.

    A hit requires both the same PDF bytes and the same conversion options, so editing
    _pipeline_options() re-converts instead of silently applying to nothing.

    Writes to a temp sibling and renames, so an interrupted conversion can't leave a
    half-populated directory that later looks like a valid cache hit. The same holds for a
    conversion docling did not finish (IncompleteConversionError): the staging dir is
    removed, nothing is cached, and the next build converts the PDF again.
    """
    cached = PDF_CACHE / spec.sha256
    if (cached / CACHE_MD_NAME).is_file():
        if not (cached / CACHE_OPTS_NAME).exists():
            # Cache dir predates pipeline.json. The options in this module have never been
            # edited since these were converted (single commit in the file's history), so the
            # current fingerprint does describe them: adopt it in place rather than spending
            # hours re-converting the whole corpus to learn nothing.
            _write_fingerprint(cached)
            return cached
        if _read_fingerprint(cached) == _pipeline_fingerprint():
            return cached
        # Options changed since this was converted (or the record is unreadable, which is no
        # evidence they didn't) — the cached markdown can't be trusted to reflect them.

    # Pre-image-extraction caches were a single <sha256>.md file; drop so we re-convert.
    legacy = PDF_CACHE / f"{spec.sha256}.md"
    if legacy.is_file():
        legacy.unlink()
    if cached.exists():
        shutil.rmtree(cached)

    PDF_CACHE.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(dir=PDF_CACHE, prefix=f".{spec.sha256[:12]}-"))
    try:
        _convert_into(spec.abs_path, staging)
        _promote(staging, cached)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    return cached


def _image_dir_name(source_path: str) -> str:
    """Per-PDF image directory, as a sibling of the output .md file.

    Namespaced by PDF stem because many PDFs share one output directory and docling's
    image filenames restart at image_000000 for every document. Runs of characters that
    would need escaping in a markdown link target (notably spaces, which several measure
    PDF filenames contain) collapse to underscores so the emitted refs stay parseable.
    """
    return f"{_UNSAFE_REF_RE.sub('_', Path(source_path).stem)}_images"


def load_pdf_docs(
    specs: list[PdfSpec], product: str, release: str, source_id: str, table_mode: str = "fast"
) -> tuple[list[Document], list[str], dict[str, tuple[str, Path]]]:
    """Convert each PDF spec into a Document, with docling's tables in `table_mode`.

    Returns (docs, warnings, image_dirs), where image_dirs maps a PDF's source_path to
    (path relative to processed/<source_id>/, cache directory holding its extracted images).
    Callers need both: the relative path is where the images are copied to, while the cache
    directory is where they can be read *during* the build — before anything is written to
    processed/ — which is what an overlay pinning one of those bitmaps has to hash.
    """
    docs: list[Document] = []
    warnings: list[str] = []
    image_dirs: dict[str, tuple[str, Path]] = {}
    _set_table_mode(table_mode)
    for spec in specs:
        try:
            cache_dir = _cache_dir_for(spec)
            md = (cache_dir / CACHE_MD_NAME).read_text(encoding="utf-8")
        except Exception as exc:  # a bad PDF is a tracked gap, not a fatal build error
            # docling's own text is of unknown length, so it is cut. Our refusal of an
            # unfinished conversion is already bounded, and its page list is the point.
            text = str(exc) if isinstance(exc, IncompleteConversionError) else str(exc)[:200]
            warnings.append(f"{spec.source_path}: docling failed: {text}")
            continue

        img_name = _image_dir_name(spec.source_path)
        cache_imgs = cache_dir / CACHE_IMG_DIR
        if cache_imgs.is_dir() and any(cache_imgs.iterdir()):
            rel_dir = (Path(spec.source_path).parent / img_name).as_posix()
            image_dirs[spec.source_path] = (rel_dir, cache_imgs)
            md = md.replace(f"]({CACHE_IMG_DIR}/", f"]({img_name}/")

        body = collapse_blank_lines(_HTML_COMMENT_RE.sub("", md))
        if not body.strip():
            warnings.append(f"{spec.source_path}: empty after conversion")
            continue
        title = spec.title or first_heading(body) or Path(spec.source_path).stem
        docs.append(
            Document(
                product=product,
                release=release,
                source_id=source_id,
                source_type="pdf",
                source_path=spec.source_path,
                title=title,
                body=body,
                extra=dict(spec.extra),
            )
        )
    return docs, warnings, image_dirs
