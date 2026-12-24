# Overlays for ComStock 2026 Release 1, prepared ahead of the release

**No build uses this folder yet.** A build reads the overlay folder of a release that has a
registry in `sources/`, and `comstock_amy2018_2026_release_1` has none until the release is
cut. Delete this file when it is.

## What is here

The 57 sidecars of `overlays/comstock_comstock_amy2018_2025_release_3/`, copied on
2026-12-24, with one line changed in each (`release:`), and two of them derived again:

| Sidecar | What changed |
|---|---|
| `upgrade_measures/measure_pdfs/96598.yaml` | Tables 5, 6, 10 and 12: pinned to the grid docling's ACCURATE table mode emits, each `why` rewritten for that grid. Tables 11 and 13: ACCURATE mode gets them right, so they moved from `tables:` to `checked:`. |
| `upgrade_measures/assets/files/ComStock Measure Doc_PV with Roof Insulation.yaml` | Tables 1 and 2: pinned again, `why` rewritten. Table 5: now right, moved to `checked:`. Table 8: new entry; ACCURATE mode displaces two cells in a table FAST mode had right. |

The other 55 sidecars hold figure descriptions and tables for captions that had no table.
In a local ACCURATE-mode build of 2025 release 3 they applied unchanged.

Each of the ten tables was compared with the ACCURATE-mode grid, the PDF's text layer and a
render of its page. A trial build of 2025 release 3 with this folder standing in for its own
applied every entry without a warning and passed `bsc validate` (58 hand-authored tables,
3 checked tables, 861 figure descriptions, 2 text repairs).

## What is left to do when the release is cut

1. **Stamp the links.** Every sidecar carries the `source_url` and `publication_url` of
   the 2025 build. After the first fetch and build, run `scripts/stamp_overlay_links.py`
   for the new release and build again; until then a sidecar whose links differ from its
   document's is skipped with a warning.
2. **Move the PV sidecar.** The measures page now links pkg_0012 as OSTI report 99409 and
   no longer as the draft in `assets/files/`. The build will read `measure_pdfs/99409.pdf`,
   and a sidecar with no document is skipped **without** a warning. Move the file to
   `upgrade_measures/measure_pdfs/99409.yaml`, set `source_path` and every `source_pdf`,
   and pin everything again against the published PDF: `source_pdf_sha256`, the table
   fingerprints (`scripts/list_tables.py`), the figure bitmaps, the page numbers. Compare
   each table with its page again.
3. **Any other PDF that was replaced upstream** reports its entries as stale ("source PDF
   changed since transcription"); those need the same.
4. **Decide about the unchecked tables.** Only the tables named in these sidecars have been
   compared with their pages. ACCURATE mode changed every grid of the 53 measure PDFs; see
   `../README.md`, "Checking every table and figure: the ResStock method".
