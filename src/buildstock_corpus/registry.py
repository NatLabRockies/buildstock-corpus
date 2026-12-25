"""Load and validate the per-release source registry (sources/<product>_<release>.yaml)."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

import yaml

from .links import is_absolute_https
from .paths import sources_file
from .status import STATUSES

SOURCE_TYPES = {"latex", "markdown", "measures", "oedi"}

# File kinds an oedi source can turn into a document (see extract/oedi.py).
OEDI_FILE_SUFFIXES = (".md", ".tsv", ".json")

# How each product spells its own name in prose (the map, the query prompt). A product
# not listed here is title-cased, which is wrong for CamelCase names: add it.
PRODUCT_NAMES = {"comstock": "ComStock", "resstock": "ResStock"}


def product_name(product: str) -> str:
    return PRODUCT_NAMES.get(product, product.title())

# Defaults for the per-product knobs below. They are the ComStock values, so a registry
# written before the fields existed keeps meaning exactly what it did.
DEFAULT_MEASURE_ID_PATTERN = r"[a-z]+_\d+"  # hvac_0001, env_0003, pkg_0012
DEFAULT_BIBLIOGRAPHY = "bibliography.bib"  # relative to the LaTeX project dir
DEFAULT_IMAGES_DIR = "figures"  # likewise; where \includegraphics targets live
DEFAULT_PDF_TABLE_MODE = "fast"  # docling TableFormer mode for a measures source's PDFs
PDF_TABLE_MODES = ("fast", "accurate")


@dataclass
class Source:
    id: str
    type: str
    # The git repo and ref a latex, markdown or measures source is cloned from. An oedi
    # source has neither: its files are downloaded from a public bucket (see base_url).
    repo: str = ""
    git_ref: str = ""
    sparse: list[str] = field(default_factory=list)
    # type-specific (only some are set depending on `type`)
    root_hint: str | None = None
    doc_glob: str | None = None
    latex_main: str | None = None
    # latex only: the BibTeX file pandoc resolves citations from, and the directory that
    # \includegraphics targets live in, both relative to latex_main's directory. ComStock's
    # project uses bibliography.bib and figures/; ResStock's files/refs.bib and images/.
    bibliography: str = DEFAULT_BIBLIOGRAPHY
    images_dir: str = DEFAULT_IMAGES_DIR
    exclude_globs: list[str] = field(default_factory=list)
    index_page: str | None = None
    # measures only. internal_dir holds measure pages the site renders itself; a site whose
    # measures are all external reports has none. The per-release upgrade map is one of two
    # things: a crosswalk CSV committed in the site repo (ComStock) or a JSON lookup published
    # with the dataset (ResStock's OEDI upgrades_lookup.json); at least one is required.
    internal_dir: str | None = None
    crosswalk_csv: str | None = None
    upgrades_lookup_url: str | None = None
    # Regex for a measure id in the index table's first column. Every match in the cell is
    # one measure (a combined row names several). ComStock ids look like hvac_0001; ResStock
    # numbers its measures 1 to 32.
    measure_id_pattern: str = DEFAULT_MEASURE_ID_PATTERN
    # measures only: docling's table-structure mode for this source's PDFs. "fast" keeps a
    # large cache warm-up short; "accurate" spends more time per table on cell structure
    # (both registries choose it). Part of the conversion-cache fingerprint.
    pdf_table_mode: str = DEFAULT_PDF_TABLE_MODE
    # source dir -> output dir, for dirs the corpus must not name the way upstream does.
    # Output-side only: source_path, input hashes, and the fetch/sparse config are never
    # rewritten.
    output_remap: dict[str, str] = field(default_factory=dict)
    # Publication status shared by every document of this source (see status.py). Required
    # for latex/markdown sources; a measures source derives it per document instead.
    status: str | None = None
    # Where the documents are published (see links.py). A markdown or measures source names
    # the live site that renders its pages and serves its files (`site_url`); a latex source
    # names the one publication its chapters are part of (`publication_url`).
    site_url: str | None = None
    publication_url: str | None = None
    # alias URL -> canonical URL, for one upstream file the index page links under more than
    # one spelling (www.nlr.gov vs docs.nlr.gov). Every link to the file is recorded under
    # the canonical one; build refuses an undeclared duplicate rather than picking one.
    canonical_urls: dict[str, str] = field(default_factory=dict)
    # External PDF URLs the index page links that are not corpus documents (release webinar
    # slide decks, for instance). Build skips them; fetch is untouched, so no re-download
    # and no overlay pins move. Recorded in the manifest as excluded_by_registry.
    exclude_urls: list[str] = field(default_factory=list)
    # Upstream files in this source's tree that the corpus leaves out on purpose, each a
    # {path, reason} pair (ResStock's two Jupyter notebook how-to guides, which the markdown
    # extractor cannot read). Declared here so the manifest and the map state the omission:
    # a reader who cannot find a page should learn it was skipped, not keep looking.
    not_converted: list[dict[str, str]] = field(default_factory=list)
    # oedi only: files published with the dataset on the OEDI data lake, a public S3 bucket.
    # `base_url` is the https URL of one folder of the bucket, ending in "/": either the data
    # lake's root for this collection or one release's folder. `files` are paths under it,
    # each becoming one document (.md as it is, .tsv and .json rendered to markdown).
    # `folder_listing`, when set, names a file fetch writes from a walk of the bucket under
    # base_url (the folder tree with real example paths), which becomes a document too; its
    # human-readable form is `browse_url`, the data lake's own folder viewer.
    base_url: str | None = None
    files: list[str] = field(default_factory=list)
    folder_listing: str | None = None
    browse_url: str | None = None


@dataclass
class Registry:
    product: str
    release: str
    sources: list[Source]
    # Facts about the release as a whole that a reader of the map needs and no document
    # states (another dataset that shares this documentation, for instance). Plain
    # sentences, written into the manifest and listed in the map as they are.
    notes: list[str] = field(default_factory=list)

    def output_remaps(self) -> dict[str, dict[str, str]]:
        """source_id -> {source_dir: output_dir} for sources that rename output dirs."""
        return {s.id: s.output_remap for s in self.sources if s.output_remap}

    def by_id(self, source_id: str) -> Source:
        for s in self.sources:
            if s.id == source_id:
                return s
        raise KeyError(f"no source '{source_id}' in registry {self.product} {self.release}")


def load_registry(product: str, release: str) -> Registry:
    path = sources_file(product, release)
    if not path.exists():
        raise FileNotFoundError(f"no source registry at {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))

    reg_product = str(data["product"])
    reg_release = str(data["release"])
    if (reg_product, reg_release) != (product, release):
        raise ValueError(
            f"registry {path} declares {reg_product} {reg_release}, expected {product} {release}"
        )

    sources: list[Source] = []
    seen_ids: set[str] = set()
    for raw in data.get("sources", []):
        src = Source(
            id=str(raw["id"]),
            type=str(raw["type"]),
            repo=str(raw.get("repo") or ""),
            git_ref=str(raw.get("git_ref") or ""),
            sparse=list(raw.get("sparse", [])),
            root_hint=raw.get("root_hint"),
            doc_glob=raw.get("doc_glob"),
            latex_main=raw.get("latex_main"),
            bibliography=str(raw.get("bibliography") or DEFAULT_BIBLIOGRAPHY),
            images_dir=str(raw.get("images_dir") or DEFAULT_IMAGES_DIR),
            exclude_globs=list(raw.get("exclude_globs", [])),
            index_page=raw.get("index_page"),
            internal_dir=raw.get("internal_dir"),
            crosswalk_csv=raw.get("crosswalk_csv"),
            upgrades_lookup_url=raw.get("upgrades_lookup_url"),
            measure_id_pattern=str(raw.get("measure_id_pattern") or DEFAULT_MEASURE_ID_PATTERN),
            pdf_table_mode=str(raw.get("pdf_table_mode") or DEFAULT_PDF_TABLE_MODE),
            output_remap=dict(raw.get("output_remap") or {}),
            status=raw.get("status"),
            site_url=raw.get("site_url"),
            publication_url=raw.get("publication_url"),
            canonical_urls=dict(raw.get("canonical_urls") or {}),
            exclude_urls=list(raw.get("exclude_urls") or []),
            not_converted=[
                {"path": str(e.get("path") or ""), "reason": str(e.get("reason") or "")}
                for e in (raw.get("not_converted") or [])
                if isinstance(e, dict)
            ],
            base_url=raw.get("base_url"),
            files=[str(f) for f in (raw.get("files") or [])],
            folder_listing=raw.get("folder_listing"),
            browse_url=raw.get("browse_url"),
        )
        if len(src.not_converted) != len(raw.get("not_converted") or []) or any(
            not e["path"].strip() or not e["reason"].strip() for e in src.not_converted
        ):
            raise ValueError(
                f"source '{src.id}': every not_converted entry needs a path and a reason"
            )
        if src.type not in SOURCE_TYPES:
            raise ValueError(f"source '{src.id}': unknown type '{src.type}'")
        if src.id in seen_ids:
            raise ValueError(f"duplicate source id '{src.id}'")
        seen_ids.add(src.id)
        _validate_source(src, path)
        sources.append(src)

    if not sources:
        raise ValueError(f"registry {path} has no sources")
    notes = data.get("notes") or []
    if not isinstance(notes, list) or any(not isinstance(n, str) or not n.strip() for n in notes):
        raise ValueError(f"registry {path}: notes must be a list of non-empty strings")
    return Registry(
        product=reg_product, release=reg_release, sources=sources, notes=[n.strip() for n in notes]
    )


def _validate_oedi(src: Source) -> None:
    """An oedi source names a bucket folder and what to read from it; nothing is cloned."""
    if src.repo or src.git_ref:
        raise ValueError(f"source '{src.id}' (oedi) must not set repo or git_ref: nothing is cloned")
    if not is_absolute_https(src.base_url) or not str(src.base_url).endswith("/"):
        raise ValueError(
            f"source '{src.id}' (oedi): base_url must be an absolute https URL of a bucket "
            f"folder, ending in '/', got {src.base_url!r}"
        )
    if "?" in src.base_url or "#" in src.base_url:
        raise ValueError(f"source '{src.id}' (oedi): base_url must not carry a query or fragment")
    if not (src.files or src.folder_listing):
        raise ValueError(f"source '{src.id}' (oedi) names no files and no folder_listing")
    names = list(src.files) + ([src.folder_listing] if src.folder_listing else [])
    for name in names:
        parts = name.split("/")
        if not name.strip() or name.startswith("/") or ".." in parts or "\\" in name:
            raise ValueError(
                f"source '{src.id}' (oedi): {name!r} must be a relative path under base_url"
            )
    for name in src.files:
        if not name.lower().endswith(OEDI_FILE_SUFFIXES):
            raise ValueError(
                f"source '{src.id}' (oedi): cannot convert {name!r}; files must end in one of "
                f"{list(OEDI_FILE_SUFFIXES)}"
            )
    # Two files that differ only in suffix would be written to one .md (see paths.output_rel).
    stems = [n.rsplit(".", 1)[0] for n in names]
    if len(set(stems)) != len(stems):
        raise ValueError(f"source '{src.id}' (oedi): two entries share one output name: {names}")
    if src.folder_listing:
        if not src.folder_listing.endswith(".json") or "/" in src.folder_listing:
            raise ValueError(
                f"source '{src.id}' (oedi): folder_listing must be a .json file name, got "
                f"{src.folder_listing!r}"
            )
        if not is_absolute_https(src.browse_url):
            raise ValueError(
                f"source '{src.id}' (oedi): a folder_listing needs browse_url, the absolute "
                f"https URL of the data lake's folder viewer, got {src.browse_url!r}"
            )
    if src.status not in STATUSES:
        raise ValueError(
            f"source '{src.id}' (oedi): status {src.status!r} must be one of {sorted(STATUSES)}"
        )


def _validate_source(src: Source, path) -> None:
    if src.type == "oedi":
        _validate_oedi(src)
        return
    if not src.repo or not src.git_ref:
        raise ValueError(f"source '{src.id}' ({src.type}) needs a repo and a git_ref")
    required = {
        "latex": ["doc_glob", "latex_main"],
        "markdown": ["doc_glob"],
        "measures": ["index_page"],
    }[src.type]
    missing = [f for f in required if not getattr(src, f)]
    if missing:
        raise ValueError(f"source '{src.id}' ({src.type}) missing required fields: {missing}")
    if src.type == "latex":
        for name in ("bibliography", "images_dir"):
            value = getattr(src, name)
            if not value.strip("/ ") or value.startswith("/") or ".." in value.split("/"):
                raise ValueError(
                    f"source '{src.id}' (latex): {name} must be a relative path inside the "
                    f"LaTeX project dir, got {value!r}"
                )
    if src.type == "measures":
        if not (src.crosswalk_csv or src.upgrades_lookup_url):
            raise ValueError(
                f"source '{src.id}' (measures) needs a per-release upgrade map: set "
                f"crosswalk_csv (a CSV in the site repo) or upgrades_lookup_url (a JSON "
                f"lookup published with the dataset)"
            )
        if src.upgrades_lookup_url is not None and not is_absolute_https(src.upgrades_lookup_url):
            raise ValueError(
                f"source '{src.id}' (measures): upgrades_lookup_url must be an absolute https "
                f"URL, got {src.upgrades_lookup_url!r}"
            )
        try:
            re.compile(src.measure_id_pattern)
        except re.error as exc:
            raise ValueError(
                f"source '{src.id}' (measures): measure_id_pattern {src.measure_id_pattern!r} "
                f"is not a valid regex: {exc}"
            ) from None
        if src.pdf_table_mode not in PDF_TABLE_MODES:
            raise ValueError(
                f"source '{src.id}' (measures): pdf_table_mode must be one of "
                f"{list(PDF_TABLE_MODES)}, got {src.pdf_table_mode!r}"
            )
        if src.status is not None:
            raise ValueError(
                f"source '{src.id}' (measures) must not set status: it is derived per "
                f"document from the index page's link kinds"
            )
    elif src.status not in STATUSES:
        raise ValueError(
            f"source '{src.id}' ({src.type}): status {src.status!r} must be one of "
            f"{sorted(STATUSES)}"
        )
    # Publication links: a site-backed source must say which site, a latex source which
    # publication. Absolute https only -- these are written into every artifact as-is.
    link_field = "publication_url" if src.type == "latex" else "site_url"
    link = getattr(src, link_field)
    if not is_absolute_https(link):
        raise ValueError(
            f"source '{src.id}' ({src.type}): {link_field} must be an absolute https URL, "
            f"got {link!r}"
        )
    for alias, canonical in src.canonical_urls.items():
        if not (is_absolute_https(alias) and is_absolute_https(canonical)):
            raise ValueError(
                f"source '{src.id}': canonical_urls entries must be absolute https URLs, "
                f"got {alias!r} -> {canonical!r}"
            )
        if alias == canonical or canonical in src.canonical_urls:
            raise ValueError(
                f"source '{src.id}': canonical_urls must map an alias to a canonical URL "
                f"that is not itself an alias ({alias!r} -> {canonical!r})"
            )
    for url in src.exclude_urls:
        if not is_absolute_https(url):
            raise ValueError(
                f"source '{src.id}': exclude_urls entries must be absolute https URLs, got {url!r}"
            )
    for src_dir, out_dir in src.output_remap.items():
        if not str(src_dir).strip("/ ") or not str(out_dir).strip("/ "):
            raise ValueError(
                f"source '{src.id}': output_remap has an empty dir ({src_dir!r} -> {out_dir!r})"
            )
