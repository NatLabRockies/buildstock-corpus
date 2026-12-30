# buildstock-corpus — for agents (Claude Code, Codex, Gemini CLI, and any other)

This repo holds the **AI-ready BuildStock corpus**: clean, release-tagged markdown
extracted from the documentation of two products, ComStock and ResStock, with a provenance
manifest. Each product has its own folder, release id and release tag:

| Product | Covers | Folder under `processed/` | Current tag |
|---|---|---|---|
| ComStock | commercial buildings | `comstock/comstock_amy2018_2026_release_1/` (137 documents, 69 measures) | `comstock_amy2018_2026_release_1-v1` |
| ResStock | housing | `resstock/resstock_amy2018_2025_release_1/` (62 documents, 32 measures) | `resstock_amy2018_2025_release_1-v1` |

ComStock's earlier release, 2025 release 3, is still here and is frozen at its last tag:
`comstock/comstock_amy2018_2025_release_3/` (118 documents, 65 measures), tag
`comstock_amy2018_2025_release_3-v3`. Read it only for a question about that release. The
two ComStock releases do not share upgrade ids: a measure's `upgrade_id` is numbered again in
each release. Four upgrade ids in the 2025 release 3 folder are wrong: before using one from
it, read "Known issue: four upgrade ids in ComStock 2025 release 3" below.

## Start here

**Pick the product first. Then read that product's `CORPUS_MAP.md`**, with a clone or
without one:

- **With a clone**, it is `processed/<product>/<release>/CORPUS_MAP.md`:
  [ComStock's map](processed/comstock/comstock_amy2018_2026_release_1/CORPUS_MAP.md) or
  [ResStock's map](processed/resstock/resstock_amy2018_2025_release_1/CORPUS_MAP.md).
- **Fetching URLs without a clone**, fetch the same file at the product's release tag; see
  "Reading without a clone" below. `index.json` is the same contents as data, for a program
  to parse: it is a single line of JSON, which some page viewers cannot display.

The map lists every document with its title, path, sections and last-updated date, plus a
measure → upgrade-id → document routing table and the corpus's known gaps. One read there
tells you which file to open; without it you are grepping 137 files (ComStock) or 62
(ResStock) blind.

## Reading without a clone

If you can fetch URLs but have no checkout, every file under `processed/` is served raw:

```
https://raw.githubusercontent.com/NatLabRockies/buildstock-corpus/<ref>/processed/<product>/<release>/<path>
```

- **Pin `<ref>` to the product's release tag** (`<release id>-v<N>`), from the table
  above; a product's newest tag is its topmost entry in `CHANGELOG.md` and its "Current"
  line in `llms.txt`. Read a release folder at its own tag: a tag is the record of that one
  folder. A tag's tree also holds the other folders as `main` had them when it was cut, and
  a tag older than a folder does not have it (the 2025 ComStock tags have no ResStock
  folder). `main` moves on every rebuild.
- **Fetch `CORPUS_MAP.md` first**, at `processed/<product>/<release>/CORPUS_MAP.md`
  (ComStock's is ~80 KB, ResStock's ~39 KB): plain markdown any tool can read, with every
  document's title, path and top-level sections, the measure → upgrade-id → document table
  and the known gaps. It names the document to open; its paths are relative to the map.
- **Use `index.json` for sizes and section files**, at
  `processed/<product>/<release>/index.json` (ComStock's is ~180 KB raw, ~24 KB
  gzip-compressed over the wire; ResStock's ~85 KB and ~11 KB). It is one line of JSON:
  parse it, or search it for the document's `corpus_path`; do not expect a page viewer to
  show it. Every
  document and measure with its `corpus_path`, `status`, `source_url`, `publication_url`,
  `bytes`, and the document's section files (`sections_dir` + `section_files`, one per H2,
  the slug being the heading). Then fetch the one section you need,
  `<sections_dir>/<name>`, usually a few KB, with its own citable line-1 header that also
  names the parent `corpus_path` and `lines`; or the whole document. `sections.json` (ComStock's
  ~430 KB raw, ~55 KB over the wire; ResStock's ~275 KB and ~33 KB) adds every heading's
  level and line range, H3 and below included; fetch it when the section file is large and
  you need one table's lines (in ResStock's guide chapter 3a, the Geometry and Envelope
  sections are about 60 KB each and hold many housing characteristics, one H4 apiece).
- **Read a `sections.json` range as the heading's own text, not its subtree.** `line_start`
  is the heading line and `line_end` the last line before the next heading of any level, so
  a heading with sub-headings spans only a line or two. To cite a table, use the range of
  the **innermost heading above it**. Example: ResStock's "Geometry Stories" (H4) is lines
  1003-1004 of chapter 3a; its saturation table sits under that characteristic's "Options"
  (H5), lines 1019-1061, and that is the range to cite. A whole H2's range is on line 1 of
  its section file (`lines:`), not in `sections.json`.
- **Check `bytes` before fetching a whole document.** 42 of ComStock's documents and 14 of
  ResStock's are over 100 KB; ComStock's Appendix A is 424 KB and ResStock's largest, the
  report 95032, is 291 KB. Fetch the section file instead, or read a line range.
- Both JSON files validate against `schemas/` in this repo.

## Reading the corpus

- **These are plain markdown files — read and grep them directly.** You do not need the
  vector index. `bsc query` exists for consumers *without* filesystem access, and it
  requires a ~1 hour `bsc index` build first.
- **Cite as `source_id/source_path`.** Every processed file opens with a one-line HTML
  comment recording the product, release, source id and upstream path it came from, plus
  its publication `status`, the `source_url` of the upstream file at its pinned commit, the
  `publication_url` a reader should be sent to, and the `corpus_version` of the build. Line
  1 alone is enough to cite the file. Quote the source id and path, not the path under
  `processed/`, so a citation survives a re-layout.
- **Images are absent from a clone.** `processed/**/*.png` is gitignored (~250 MB,
  regenerable), so image references point at files that are not there. Tables and figures
  marked *hand-authored* in the map were transcribed from those images, so their content is
  present as text even when the picture is not.
- **Each folder is one dataset release of one product.** Do not mix facts across products
  or releases; the release tag is part of every claim. Tables of similar name can sit close
  together (ResStock's Geometry Stories, Geometry Story Bin and Geometry Building Type
  Height): cite the one whose heading matches the question, with its line range.

## Citing

Every document's line 1 names its publication `status`, both URLs and the `corpus_version`.
How to cite depends on the status:

- **`osti_pdf`** — a report with an OSTI number. Cite the `publication_url` (the OSTI URL);
  it is the publication of record and does not depend on this corpus.
- **`site_page`** — a page or PDF the product's site publishes without an OSTI number (ResStock's technical reference guide is one). Cite
  the `publication_url` **and the `corpus_version`**, and say the document has no OSTI
  number. It can be revised in place upstream; the corpus version is what pins the text
  you read.
- **`dataset_file`** — a file published beside the data on the OEDI data lake: a README, a
  data dictionary, the upgrade lookup, or the generated listing of a release's folders
  (a source of type `oedi`; ComStock 2026 release 1 is the first build with them, in its
  `oedi_data_lake/` and `oedi_release/` folders). Cite the `publication_url` (the
  file's address on the data lake) **and the `corpus_version`**, and say it has no OSTI
  number. The file can be replaced in place upstream; its `source_url` carries the S3
  version id of the bytes the corpus read (`?versionId=...`), so that link still returns the
  text you are quoting. The folder listing is generated, not published: its `source_url` is
  the bucket list request it was built from, and its first lines give the date of the
  listing.
- **`missing`** — a measure listed in the crosswalk with no documentation. There is nothing
  to cite; say so rather than citing the nearest document.

In every case also name `source_id/source_path` and the `corpus_version`, so the claim
traces to the exact file and build it came from. When quoting a passage from a long
document, add a line range: the innermost heading's from `sections.json` (see "Reading
without a clone"), a whole H2's from its section file's line 1, or a retrieved chunk's own
`line_start`–`line_end` (every chunk in `chunks.jsonl` carries them, with its heading path
in `section` and its `corpus_version`).

## Known issue: four upgrade ids in ComStock 2025 release 3

Found 2026-12-29. In `comstock/comstock_amy2018_2025_release_3/`, four measures are listed
with another measure's upgrade id. The wrong ids are in three files of that folder,
`CORPUS_MAP.md` (the measure table), `index.json` (`measures`) and `crosswalk.json`, at all
three tags of that release. The measure documents themselves are not affected. Use these ids:

| Measure | Document | Id in those files | Correct id |
|---|---|---|---|
| env_0006, Code Envelope | `upgrade_measures/measure_pdfs/96598.md` | 49 | 53 |
| hvac_0009, Air Side Economizers for AHUs | `upgrade_measures/measure_pdfs/86105.md` | 21 | 19 |
| pkg_0003, wall and roof insulation, new windows, LED lighting, HP-RTU and ASHP boiler | `upgrade_measures/measure_pdfs/86602.md` | 52 | 56 |
| pkg_0004, LED lighting, standard performance HP-RTU and ASHP boiler | `upgrade_measures/measure_pdfs/89126.md` | 53 | 57 |

- **Looking a measure up by id in that folder.** Ids 21, 49 and 52 each list two measures
  there. The right one is Energy Recovery for AHUs (hvac_0008) for 21, Roof Insulation
  (env_0002) for 49 and New Windows (env_0005) for 52. Id 53 lists pkg_0004; it is Code
  Envelope (env_0006). Ids 19, 56 and 57 list no measure.
- **The two package names.** For pkg_0003 and pkg_0004, do not rely on the `upgrade_name` in
  those files either. The published data has the names of these two packages reversed, which
  the release's known-issue page explains; it is in the folder at
  `github_site/docs/resources/explanations/2025_release_3_packages_known_issue.md` and gives
  the name to use for each.
- **Where the correct ids are published.** `measure_name_crosswalk.csv` beside the 2025
  release 3 data on the OEDI data lake gives all four; `upgrades_lookup.json` beside it names
  ids 19 and 53; the known-issue page gives the two packages. To cite one of these four ids,
  cite the data lake's file, not the corpus:
  `https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/comstock_amy2018_release_3/measure_name_crosswalk.csv`
- **Why the folder still says otherwise.** It was built from the ComStock site's
  `measure_name_crosswalk_2025_3.csv`, which carried the wrong ids until it was corrected on
  2026-12-29. The folder is frozen at `comstock_amy2018_2025_release_3-v3` and a tag never
  moves, so its three files keep the old ids.
- **Not affected.** ComStock 2026 release 1: all 69 of its upgrade ids agree with the
  `upgrades_lookup.json` published beside its data.

## Do not run `bsc fetch`

It re-downloads every source PDF, moves every source clone to its ref (a branch ref such
as the site's `main` to the remote tip), and can invalidate the hand-authored overlay hash
pins in `overlays/`, which is how transcribed tables prove they match their source.
Everything under `processed/` is already committed — you do not need to fetch or build to
read it.

If you changed something and need to regenerate, name the product and its release (with two
products registered, `bsc` no longer guesses):

```bash
uv run bsc map      --product comstock --release comstock_amy2018_2026_release_1   # seconds, needs no raw/
uv run bsc validate --product comstock --release comstock_amy2018_2026_release_1   # provenance invariants
uv run bsc map      --product resstock --release resstock_amy2018_2025_release_1
uv run bsc validate --product resstock --release resstock_amy2018_2025_release_1
```

## Provenance is load-bearing

`manifest.json` records the sha256 of every artifact's bytes and `bsc validate` recomputes
them, so **editing anything under `processed/` by hand turns validation red**. Those files
are build output. Change the extractor or an overlay in `overlays/`, then rebuild.

`CORPUS_MAP.md` is likewise generated — it stamps the manifest hash it came from, and
`bsc validate` reports it stale if the manifest has moved on. Regenerate with `bsc map`.

The Chroma index under `index/` (gitignored) is not part of the release record, so a stale
one is a **warning**, not a failure: `bsc validate` says so when the store is older than
`chunks.jsonl` or holds a different number of records. Re-run `bsc index` after any build
that changed `chunks.jsonl`.
