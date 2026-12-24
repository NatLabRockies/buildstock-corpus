"""OEDI data lake files -> markdown documents.

The data lake is where the dataset itself is published, and a handful of small text files
there say what the data means: a README for the whole collection and one per release, a
data dictionary (every column with its type, unit and description), an enumeration
dictionary (what each coded value stands for), and an upgrade id -> name lookup. A reader
of the documentation alone cannot answer "what does this column mean, in what unit" or
"where is the file for this state"; these files can, and they are the dataset's own word.

One document per file `bsc fetch` downloaded for an `oedi` source (see fetch._fetch_oedi):

  .md    kept as written. HTML comments are dropped, as on the site pages, and a relative
         link is made absolute against the file's own URL, since what it points at is a
         file beside it in the bucket, not something in this corpus.
  .tsv   a dictionary, rendered one entry per paragraph and grouped under headings so a
         reader can fetch one group (see render_data_dictionary, render_enumerations). A
         TSV that is neither dictionary becomes a plain table.
  .json  the upgrades lookup becomes a two-column table; any other JSON is kept as JSON.

and one for the folder listing fetch wrote from a walk of the bucket (see
fetch.walk_bucket): the release's folder tree with real example paths.

Everything is rendered from the downloaded bytes alone, with no network access, so a build
is reproducible from raw/. Values are transcribed, not tidied: a column name, a unit or a
description is written exactly as the file gives it.
"""

from __future__ import annotations

import csv
import io
import json
import re
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit

from ..normalize import Document, collapse_blank_lines, first_heading

SOURCE_TYPE = "oedi"

_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_MD_LINK_RE = re.compile(r"(\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_YEAR_RE = re.compile(r"^\d{4}$")
_IMAGE_KINDS = {".jpg", ".jpeg", ".png", ".gif", ".svg"}

# Folders of one shape, shown as one entry (see _folder_blocks).
_COLLAPSE_SIBLINGS = 4
_IMAGES_SHOWN = 3


def folder_label(base_url: str) -> str:
    """What a reader calls the bucket folder at `base_url`.

    A release folder is named as the data lake names it, `<year>/<release>`
    (`2025/comstock_amy2018_release_3`); any other folder by its last path segment.
    """
    parts = [p for p in urlsplit(base_url).path.split("/") if p]
    if len(parts) >= 2 and _YEAR_RE.match(parts[-2]):
        return "/".join(parts[-2:])
    return parts[-1] if parts else base_url


def _code(text: str) -> str:
    """`text` as inline code, so a name with underscores or asterisks reads as written."""
    return f"`` {text} ``" if "`" in text else f"`{text}`"


def _n(count: int, noun: str, complete: bool = True) -> str:
    """`3 columns`, `1 column`, `5,000+ files`: a count with its noun in the right number."""
    return f"{count:,}{'' if complete else '+'} {noun}{'' if count == 1 and complete else 's'}"


def _bytes(n: int) -> str:
    """A byte count with a rounded unit beside it once it is large enough to want one."""
    for unit, size in (("GB", 1 << 30), ("MB", 1 << 20), ("KB", 1 << 10)):
        if n >= size:
            return f"{n:,} bytes, {n / size:.1f} {unit}"
    return f"{n:,} bytes"


# --- markdown ---------------------------------------------------------------------------


def clean_oedi_markdown(text: str, url: str) -> str:
    """A data lake markdown file as a corpus document body.

    The files are plain markdown already. Two things change: HTML comments go (authoring
    notes, as on the site pages), and a relative link becomes the absolute URL it means.
    `[catalog.json](catalog.json)` in the README points at the file beside it in the
    bucket; left relative it would point at a file this corpus does not hold. Links inside
    fenced code are part of the code and are left alone.
    """
    text = _HTML_COMMENT_RE.sub("", text.replace("\r\n", "\n"))

    def absolute(m: re.Match) -> str:
        target = m.group(2)
        if target.startswith(("#", "mailto:")) or "://" in target:
            return m.group(0)
        return f"{m.group(1)}{urljoin(url, target)}{m.group(3)}"

    out: list[str] = []
    in_fence = False
    for line in text.split("\n"):
        if _FENCE_RE.match(line):
            in_fence = not in_fence
        out.append(line if in_fence else _MD_LINK_RE.sub(absolute, line))
    return collapse_blank_lines("\n".join(out))


# --- TSV dictionaries -------------------------------------------------------------------


def read_tsv(text: str) -> tuple[list[str], list[str], list[dict[str, str]]]:
    """(comment lines, header, rows) of a data lake TSV.

    A standardized dictionary may open with a `#` provenance comment (the data lake's
    README says readers skip it with `comment='#'`); those lines are returned apart, not
    lost. Rows are read by header name, never by position, as that README asks: the column
    order differed between releases. No quoting is interpreted: a tab is the only
    separator the format has.
    """
    lines = text.replace("\r\n", "\n").lstrip("\ufeff").split("\n")
    comments = [ln for ln in lines if ln.startswith("#")]
    data = [ln for ln in lines if ln.strip() and not ln.startswith("#")]
    reader = csv.reader(io.StringIO("\n".join(data)), delimiter="\t", quoting=csv.QUOTE_NONE)
    table = list(reader)
    if not table:
        return comments, [], []
    header = [h.strip() for h in table[0]]
    rows = [
        {h: (row[i].strip() if i < len(row) else "") for i, h in enumerate(header)}
        for row in table[1:]
    ]
    return comments, header, rows


_ONE_GROUP_FAMILIES = frozenset({"in"})


def _one_group_families(field_names: list[str]) -> frozenset[str]:
    """The name families (first name part) that are filed under one heading each.

    `in` always: an input's second part is the characteristic itself (`in.vintage`), which
    would make a group of every column. And any family whose every column is
    `family.name` with nothing after it, for the same reason: the 2026 ComStock release has
    39 `applicability.<measure>` columns, one per measure, and they read as one list. A
    family with even one deeper name (`calc.segment` beside `calc.weighted.sqft`) keeps its
    two-part groups.
    """
    dots: dict[str, set[int]] = {}
    for name in field_names:
        parts = name.split(".")
        if len(parts) >= 2 and parts[0]:
            dots.setdefault(parts[0], set()).add(name.count("."))
    return _ONE_GROUP_FAMILIES | {family for family, seen in dots.items() if seen == {1}}


def _group_key(field_name: str, one_group: frozenset[str] = _ONE_GROUP_FAMILIES) -> str:
    """The heading a column is filed under: the family alone for a family in `one_group`
    (`in`, see `_one_group_families`), the first two name parts for anything else that has
    a prefix (`out.electricity`, `calc.weighted`), and "" for a column with no prefix at
    all (`bldg_id`, `weight`).
    """
    parts = field_name.split(".")
    if len(parts) < 2 or not parts[0]:
        return ""
    return parts[0] if parts[0] in one_group else ".".join(parts[:2])


_NO_PREFIX_HEADING = "Columns without a prefix"


def render_data_dictionary(text: str, title: str, file_name: str) -> str:
    """`data_dictionary.tsv` as markdown: one paragraph per column, grouped by name prefix.

    A paragraph, not a table row, because the retrieval chunker cuts a long table mid-row
    and a search that returns one line should return the whole definition: the column name,
    then every field the TSV gives for it, each labelled. A field whose value is the same
    for every column (`field_location` is `metadata` throughout this release) is stated
    once above the groups and not repeated 1,300 times. `allowable_enumerations` is written
    only where the TSV lists some; the note above the groups says so.

    Groups are H2 headings, so each is also its own section file: `in.*` for the inputs,
    then the first two name parts of everything else (`out.electricity.*`), except that a
    family of one-level names is one group (`applicability.*`; see `_one_group_families`).
    The names and their order are the file's own.
    """
    comments, header, rows = read_tsv(text)
    name_col = "field_name"
    known = ["data_type", "units", "field_description", "allowable_enumerations"]
    constant = {
        h: rows[0][h]
        for h in header
        if h != name_col and rows and len({r[h] for r in rows}) == 1 and len(rows) > 1
    }
    flags = [h for h in header if h not in (name_col, *known) and h not in constant]

    one_group = _one_group_families([r[name_col] for r in rows])
    groups: dict[str, list[dict[str, str]]] = {}
    for r in rows:
        groups.setdefault(_group_key(r[name_col], one_group), []).append(r)
    ordered = ([""] if "" in groups else []) + [g for g in groups if g]

    out = [
        f"# {title}",
        "",
        f"The data dictionary published with this release on the OEDI data lake, "
        f"{_code(file_name)}: one entry per column of the metadata and annual results files, "
        f"{len(rows):,} in all. Each entry is the column's name as it is spelled in the data, "
        f"then what the file says about it, in the file's own words.",
        "",
        "The file's fields are " + ", ".join(_code(h) for h in header) + ".",
    ]
    for h, v in constant.items():
        out += ["", f"{_code(h)} is {_code(v)} for every column, so the entries do not repeat it."]
    out += [
        "",
        "An entry gives `allowable_enumerations` only when the file lists some; for every "
        "other column the file's value is `n/a`. Enumerations are separated by `|`, as in the "
        "file. Columns are grouped by the start of their name: "
        + ", ".join(_code(_group_heading(g)) for g in ordered)
        + ".",
    ]
    for c in comments:
        out += ["", f"The file opens with this comment line: {_code(c)}"]
    for g in ordered:
        members = groups[g]
        out += ["", f"## {_group_heading(g)}", ""]
        out.append(
            f"{_n(len(members), 'column')} with no `in.`, `out.` or `calc.` prefix."
            if not g
            else f"{_n(len(members), 'column')} whose name starts with {_code(g + '.')}."
        )
        for r in members:
            facts = []
            if "data_type" in header and "data_type" not in constant:
                facts.append(f"data type: {r['data_type']}")
            if "units" in header and "units" not in constant:
                facts.append(f"units: {r['units']}")
            facts += [f"{h}: {r[h]}" for h in flags]
            entry = f"{_code(r[name_col])} ({'; '.join(facts)}): {r.get('field_description', '')}"
            enums = r.get("allowable_enumerations", "")
            if enums and enums.lower() != "n/a":
                entry += f"\nAllowable enumerations: {_code(enums)}"
            out += ["", entry]
    return collapse_blank_lines("\n".join(out))


def _group_heading(group: str) -> str:
    return f"{group}.*" if group else _NO_PREFIX_HEADING


def render_enumerations(text: str, title: str, file_name: str) -> str:
    """`enumeration_dictionary.tsv` as markdown: one H2 per column, one paragraph per value.

    A column's values are what a reader looks up together ("what are the HVAC system
    types?"), so each column is a heading, and so a section file of its own. Columns keep
    the order of their first row in the file.
    """
    comments, header, rows = read_tsv(text)
    col, enum, desc = "metadata_column", "enumeration", "enumeration_description"
    groups: dict[str, list[dict[str, str]]] = {}
    for r in rows:
        groups.setdefault(r[col], []).append(r)
    out = [
        f"# {title}",
        "",
        f"The enumeration dictionary published with this release on the OEDI data lake, "
        f"{_code(file_name)}: what each value of an enumerated metadata column stands for. "
        f"{_n(len(rows), 'value')} of {_n(len(groups), 'column')}, in the file's own words; "
        f"one heading per column.",
        "",
        "The file's fields are " + ", ".join(_code(h) for h in header) + ".",
    ]
    for c in comments:
        out += ["", f"The file opens with this comment line: {_code(c)}"]
    for name, members in groups.items():
        out += ["", f"## {name}", "", f"{_n(len(members), 'value')} of {_code(name)}."]
        for r in members:
            out += ["", f"{_code(r[enum])}: {r.get(desc, '')}"]
    return collapse_blank_lines("\n".join(out))


def _table(header: list[str], rows: list[list[str]]) -> list[str]:
    def cell(v: str) -> str:
        return str(v).replace("|", "\\|").replace("\n", " ").strip()

    lines = ["| " + " | ".join(cell(h) for h in header) + " |", "|" + " --- |" * len(header)]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows]
    return lines


def render_tsv(text: str, title: str, file_name: str) -> str:
    """A TSV by what its header says it is; one that is neither dictionary is a table."""
    _comments, header, rows = read_tsv(text)
    if "field_name" in header and "field_description" in header:
        return render_data_dictionary(text, title, file_name)
    if {"metadata_column", "enumeration"} <= set(header):
        return render_enumerations(text, title, file_name)
    out = [f"# {title}", "", f"{_code(file_name)}, {_n(len(rows), 'row')}, as published.", ""]
    out += _table(header, [[r[h] for h in header] for r in rows])
    return collapse_blank_lines("\n".join(out))


# --- JSON -------------------------------------------------------------------------------


def render_json(text: str, title: str, file_name: str) -> str:
    """The upgrades lookup (a flat object of id -> name) as a table; other JSON as JSON."""
    data = json.loads(text)
    out = [f"# {title}", ""]
    if isinstance(data, dict) and data and all(isinstance(v, str) for v in data.values()):
        out += [
            f"The upgrade lookup published with this release on the OEDI data lake, "
            f"{_code(file_name)}: {len(data):,} entries, each an upgrade id and the name of "
            f"that upgrade in this release, in the file's order. The id is the number the "
            f"release's `upgrade=<id>` folders and `upgrade<id>` file names carry.",
            "",
        ]
        out += _table(["Upgrade id", "Upgrade name"], [[k, v] for k, v in data.items()])
    else:
        out += [f"{_code(file_name)}, as published.", "", "```json"]
        out += json.dumps(data, indent=2, ensure_ascii=False).split("\n")
        out += ["```"]
    return collapse_blank_lines("\n".join(out))


# --- folder listing ---------------------------------------------------------------------


def _count(n: int, complete: bool) -> str:
    return f"{n:,}" if complete else f"{n:,}+"


def _kinds(kinds: dict[str, int], complete: bool) -> str:
    if len(kinds) == 1:
        return f"all {_code(next(iter(kinds)))}"
    return ", ".join(f"{_code(k)} {_count(n, complete)}" for k, n in kinds.items())


def _pattern(path: str) -> str:
    """A folder path with each partition value replaced by its name in angle brackets."""
    return "/".join(
        f"{p.split('=', 1)[0]}=<{p.split('=', 1)[0]}>" if "=" in p else p for p in path.split("/")
    )


def _before_partition(path: str) -> str:
    """The part of a folder path above its first partition folder, with a trailing slash."""
    kept = []
    for p in path.rstrip("/").split("/"):
        if "=" in p:
            break
        kept.append(p)
    return "/".join(kept) + "/" if kept else ""


def _file_lines(files: dict, base_url: str, where: str) -> list[str]:
    """Bullets for one folder's files: how many, of what kind, and the examples."""
    if not files or not files.get("count"):
        return []
    complete = files.get("complete", True)
    examples = files.get("examples") or []
    lines = [
        f"- Files in {_code(where) if where else 'the release folder'}: "
        f"{_count(files['count'], complete)} ({_kinds(files.get('kinds') or {}, complete)})."
    ]
    shown = examples
    if len(examples) > _IMAGES_SHOWN and set(files.get("kinds") or {}) <= _IMAGE_KINDS:
        shown = examples[:_IMAGES_SHOWN]  # a folder of plots: a few names say what it holds
    all_listed = complete and len(shown) == files["count"]
    first = shown[0]
    lines.append(
        f"- {'First file' if not all_listed else 'File' if len(shown) == 1 else 'Files'}: "
        f"{_code(first['key'])} ({_bytes(first['bytes'])}), at "
        f"<{base_url}{quote(first['key'], safe='/=')}>"
    )
    for e in shown[1:]:
        lines.append(f"- {_code(e['key'].rsplit('/', 1)[-1])} ({_bytes(e['bytes'])})")
    if not all_listed and len(shown) > 1:
        lines.append(f"- and {_count(files['count'] - len(shown), complete)} more.")
    return lines


def _partition_line(part: dict, parent_path: str) -> str:
    values = [_code(v) for v in part.get("first_values") or []]
    if part.get("last_value"):
        values += ["…", _code(part["last_value"])]
    elif part["count"] > len(part.get("first_values") or []):
        values.append("…")
    under = f" in {_code(parent_path)}" if "=" in parent_path else ""
    return (
        f"- Partition {_code(part['name'] + '=')}{under}: "
        f"{_n(part['count'], 'value', part.get('complete', True))}: {', '.join(values)}. "
        f"Walked: {_code(part['name'] + '=' + part['walked_value'])}."
    )


def _is_leaf(node: dict) -> bool:
    return not node.get("partition") and not node.get("folders") and not node.get("not_walked")


def _folder_blocks(node: dict, base_url: str, partitions: list[str]) -> list[tuple[str, list[str]]]:
    """(folder path above its partitions, bullet lines) for every folder under `node` that
    holds files, in walk order.

    `partitions` carries the partition bullets of the folders above, so a block states the
    whole path it took to reach its files. Sibling folders of one shape (the same kinds of
    file, nothing below them) are one block naming them all, with the first as the example:
    a release has a plot folder per building type, and fifteen identical entries would bury
    the data folders.
    """
    blocks: list[tuple[str, list[str]]] = []
    path = node["path"]
    lines: list[str] = []
    if node.get("not_walked"):
        lines.append(f"- Not walked: {node['not_walked']}.")
    lines += _file_lines(node.get("files") or {}, base_url, path)
    if lines:
        head = [f"- Path pattern: {_code(_pattern(path))}"] + partitions if partitions else []
        blocks.append((_before_partition(path), head + lines))

    part = node.get("partition")
    children = node.get("folders") or []
    if part and children:
        blocks += _folder_blocks(children[0], base_url, partitions + [_partition_line(part, path)])
        return blocks

    shapes = {tuple(sorted((c.get("files") or {}).get("kinds") or {})) for c in children}
    if len(children) >= _COLLAPSE_SIBLINGS and all(_is_leaf(c) for c in children) and len(shapes) == 1:
        names = [_code(c["path"][len(path):]) for c in children]
        counts = sorted({(c.get("files") or {}).get("count", 0) for c in children})
        span = _n(counts[0], "file") if len(counts) == 1 else f"{counts[0]:,} to {counts[-1]:,} files"
        more = len(node.get("folders_not_walked") or [])
        group = [
            f"- {_n(len(children), 'folder')} of one shape in {_code(path)}"
            + (f" (and {more} more not walked)" if more else "")
            + f", each holding {span}: {', '.join(names)}.",
        ]
        group += _file_lines(children[0].get("files") or {}, base_url, children[0]["path"])
        blocks.append((_before_partition(path), (partitions or []) + group))
        return blocks
    for c in children:
        blocks += _folder_blocks(c, base_url, partitions)
    if node.get("folders_not_walked"):
        skipped = ", ".join(_code(n) for n in node["folders_not_walked"])
        blocks.append((_before_partition(path), [f"- Folders not walked in {_code(path)}: {skipped}."]))
    return blocks


def render_folder_listing(listing: dict, title: str) -> str:
    """The bucket walk (fetch.walk_bucket) as markdown: one H2 per top-level folder.

    Every path is one the bucket returned; the prose around them only says how the walk
    was bounded. Under a top-level folder, each folder that holds files gets an H3 named
    by its path down to the first partition folder (`timeseries_aggregates/by_state/`),
    then the pattern of the full path, the partitions on the way with their value counts,
    and real file names with sizes and the URL of the first.
    """
    base_url = listing["base_url"]
    limits = listing.get("limits") or {}
    cap = limits.get("pages_per_folder", 0) * limits.get("entries_per_page", 0)
    tree = listing["tree"]
    out = [
        f"# {title}",
        "",
        f"A map of this release's folder on the OEDI data lake, made by listing the public "
        f"bucket on {listing['listed']} ({listing.get('list_requests', 0):,} list requests). "
        f"Every path below was returned by the bucket on that day; none is inferred from a "
        f"naming rule. Paths are relative to the release folder:",
        "",
        f"<{base_url}>",
        "",
        "The URL of a file is that address followed by the file's path. A folder named "
        "`name=value` (`upgrade=0`, `state=AK`) is a partition: one folder per value. Only "
        "the first value of each partition was walked, in the bucket's key order, so `10` "
        "sorts before `2`; the count and the first values are given, and the other values' "
        "folders are laid out the same way."
        + (
            f" A count ending in `+` is a lower bound: the folder holds more than {cap:,} "
            f"entries, and counting stopped there."
            if cap
            else ""
        ),
    ]
    top_files = _file_lines(tree.get("files") or {}, base_url, "")
    if top_files:
        out += ["", "## Files at the top level", ""] + top_files
    for child in tree.get("folders") or []:
        top = child["path"]
        out += ["", f"## {top}"]
        last = top
        for head, lines in _folder_blocks(child, base_url, []):
            if head and head != last:  # two blocks of one folder share its heading
                out += ["", f"### {head}"]
                last = head
            out += [""] + lines
    if tree.get("folders_not_walked"):
        out += ["", "## Folders not walked", ""]
        out += [f"- {_code(n)}" for n in tree["folders_not_walked"]]
    return collapse_blank_lines("\n".join(out))


# --- documents --------------------------------------------------------------------------

_TITLES = {
    "data_dictionary": "Data dictionary",
    "enumeration_dictionary": "Enumeration dictionary",
    "upgrades_lookup": "Upgrades lookup",
}


def _generated_title(path: str, label: str) -> str:
    stem = Path(path).stem
    name = _TITLES.get(stem, stem.replace("_", " ").capitalize())
    return f"{name} ({Path(path).name}) of {label}"


def load_oedi_docs(
    raw_dir: Path, src_state: dict, product: str, release: str, source_id: str
) -> tuple[list[Document], list[str]]:
    """One Document per file fetch recorded for an oedi source, in the registry's order.

    `raw_dir` is where fetch put the source's files (fetch.oedi_raw_dir). A file that is
    recorded but absent, or that does not parse, is a warning and no document, as a PDF
    docling cannot read is. Each document is dated by the object's Last-Modified time on the
    bucket (the listing by the day it was walked).
    """
    docs: list[Document] = []
    warnings: list[str] = []
    label = folder_label(src_state.get("base_url") or "")
    for entry in src_state.get("inputs") or []:
        rel = entry["path"]
        path = raw_dir / rel
        if not path.is_file():
            warnings.append(f"{rel}: recorded by fetch but not on disk; re-run bsc fetch --source {source_id}")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        suffix = path.suffix.lower()
        try:
            if entry.get("generated"):
                title = f"Folder structure and example file paths of {label} on the OEDI data lake"
                body = render_folder_listing(json.loads(text), title)
            elif suffix == ".md":
                body = clean_oedi_markdown(text, entry["publication_url"])
                title = first_heading(body) or f"{Path(rel).name} of {label}"
            elif suffix == ".tsv":
                title = _generated_title(rel, label)
                body = render_tsv(text, title, Path(rel).name)
            elif suffix == ".json":
                title = _generated_title(rel, label)
                body = render_json(text, title, Path(rel).name)
            else:
                warnings.append(f"{rel}: no converter for {suffix or 'a file with no suffix'}")
                continue
        except (ValueError, KeyError) as exc:  # malformed JSON, a dictionary missing a column
            warnings.append(f"{rel}: could not be rendered: {str(exc)[:200]}")
            continue
        if not body.strip():
            warnings.append(f"{rel}: empty after conversion")
            continue
        extra = {}
        if entry.get("last_modified"):
            extra = {
                "date_last_updated": entry["last_modified"],
                "date_last_updated_source": "bucket_listing" if entry.get("generated") else "s3_last_modified",
            }
        docs.append(
            Document(
                product=product,
                release=release,
                source_id=source_id,
                source_type=SOURCE_TYPE,
                source_path=rel,
                title=title,
                body=body,
                extra=extra,
            )
        )
    return docs, warnings
