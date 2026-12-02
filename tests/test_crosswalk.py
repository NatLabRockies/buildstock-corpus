"""Index-page parsing + crosswalk join — the measure->doc->release versioning anchor."""

from __future__ import annotations

from buildstock_corpus.extract.crosswalk import _release_columns, build_crosswalk
from buildstock_corpus.extract.doc_dates import DocDate
from buildstock_corpus.extract.measures_index import (
    local_pdf_paths,
    parse_index,
)

RELEASE = "comstock_amy2018_2025_release_3"

INDEX_PATH = "docs/upgrade_measures/upgrade_measures.md"

# Exercises all four link forms plus a combined "shares one doc" row.
INDEX_MD = """\
# Upgrade Measures

| Measure ID | Documentation | Initial Release |
|---|---|---|
| ltg_0003 | [LED Lighting]({{site.baseurl}}{% link docs/upgrade_measures/ltg_led.md %}) | 2024-1 |
| hvac_0001 | [Heat Pump](https://docs.nlr.gov/docs/fy25osti/95002.pdf) | 2025-1 |
| env_0002 | [Roof Insulation][8] | 2025-2 |
| dr_0005 / dr_0006 | Coming Soon** | 2025-3 |

[8]: ../../assets/files/env_roof.pdf
"""


def _by_id(refs):
    return {r.measure_id: r for r in refs}


def test_parse_index_all_link_forms():
    refs = parse_index(INDEX_MD, INDEX_PATH)
    by_id = _by_id(refs)

    # combined row yields one ref per id, sharing the (here empty) doc
    assert set(by_id) == {"ltg_0003", "hvac_0001", "env_0002", "dr_0005", "dr_0006"}

    assert by_id["ltg_0003"].kind == "internal_md"
    assert by_id["ltg_0003"].target == "docs/upgrade_measures/ltg_led.md"
    assert by_id["ltg_0003"].name == "LED Lighting"
    assert by_id["ltg_0003"].initial_release == "2024-1"

    assert by_id["hvac_0001"].kind == "external_pdf"
    assert by_id["hvac_0001"].target == "https://docs.nlr.gov/docs/fy25osti/95002.pdf"

    # reference-style relative link resolved against the index dir (.. collapsed)
    assert by_id["env_0002"].kind == "local_pdf"
    assert by_id["env_0002"].target == "assets/files/env_roof.pdf"

    # plain-text (no link) measures are tracked gaps
    assert by_id["dr_0005"].kind == "none" and by_id["dr_0005"].target is None
    assert by_id["dr_0006"].kind == "none"


def test_columns_after_the_third_are_ignored():
    """The sites add a fourth column, a Liquid include that links the corpus's own text copy
    of each document. It must not change what a row parses to, above all the release."""
    link = '{% include corpus_text_link.html pdf="95002.pdf" %}'
    wide_lines = []
    for line in INDEX_MD.splitlines():
        if line.startswith("| Measure ID"):
            line += " Text Version for AI Agents and LLMs |"
        elif line.startswith("|---"):
            line += "---|"
        elif line.startswith("| dr_0005"):
            line += " |"  # an undocumented measure's cell is empty
        elif line.startswith("|"):
            line += f" {link} |"
        wide_lines.append(line)
    wide = "\n".join(wide_lines) + "\n"
    assert wide != INDEX_MD

    assert parse_index(wide, INDEX_PATH) == parse_index(INDEX_MD, INDEX_PATH)
    assert _by_id(parse_index(wide, INDEX_PATH))["hvac_0001"].initial_release == "2025-1"


def test_local_pdf_paths_deduped_sorted():
    refs = parse_index(INDEX_MD, INDEX_PATH)
    assert local_pdf_paths(refs) == ["assets/files/env_roof.pdf"]


CSV = """\
measure_id,measure_documentation_name,public_repo_measure_folder_name,2025_comstock_amy2018_release_3_upgrade_id,2025_comstock_amy2018_release_3_upgrade_name
hvac_0001,Heat Pump,upgrade_hvac_0001,15,Heat Pump RTU
env_0002,Roof Insulation,upgrade_env_0002,,
dr_0005,Demand Response,upgrade_dr_0005,,
xyz_0009,Orphan Measure,upgrade_xyz_0009,3,Orphan
"""


def test_build_crosswalk_join_counts_and_gaps(tmp_path):
    csv_path = tmp_path / "crosswalk.csv"
    csv_path.write_text(CSV, encoding="utf-8")
    refs = parse_index(INDEX_MD, INDEX_PATH)

    cw = build_crosswalk(csv_path, refs, RELEASE)

    # 4 CSV rows + 2 index-only measures (ltg_0003, dr_0006) = 6; covered/gaps partition them
    assert cw["counts"] == {"measures": 6, "covered": 3, "gaps": 3}

    by_id = {m["measure_id"]: m for m in cw["measures"]}
    # release-present measure carries its per-release upgrade id/name
    assert by_id["hvac_0001"]["in_release"] is True
    assert by_id["hvac_0001"]["upgrade_id"] == "15"
    assert by_id["hvac_0001"]["upgrade_name"] == "Heat Pump RTU"
    # covered but not present in this release
    assert by_id["env_0002"]["in_release"] is False
    assert by_id["env_0002"]["doc_kind"] == "local_pdf"
    # index-only measure with no CSV row is still tracked
    assert by_id["ltg_0003"]["doc_kind"] == "internal_md"

    # publication status: OSTI by URL, site-served page or PDF alike, gaps are missing
    assert by_id["hvac_0001"]["status"] == "osti_pdf"
    assert by_id["ltg_0003"]["status"] == "site_page"
    assert by_id["env_0002"]["status"] == "site_page"
    assert by_id["dr_0005"]["status"] == "missing"  # listed, no link
    assert by_id["dr_0006"]["status"] == "missing"  # index-only, no link
    assert by_id["xyz_0009"]["status"] == "missing"  # CSV-only, never in the index

    gap_ids = {g["measure_id"] for g in cw["gaps"]}
    assert gap_ids == {"dr_0005", "dr_0006", "xyz_0009"}
    # a CSV measure absent from the index is a distinct gap reason
    xyz_gap = next(g for g in cw["gaps"] if g["measure_id"] == "xyz_0009")
    assert "index" in xyz_gap["reason"]


def test_measures_carry_their_documents_date_and_its_source(tmp_path):
    """date_last_updated answers 'how current is this doc', so it travels with its source."""
    csv_path = tmp_path / "crosswalk.csv"
    csv_path.write_text(CSV, encoding="utf-8")
    refs = parse_index(INDEX_MD, INDEX_PATH)
    dates = {
        "https://docs.nlr.gov/docs/fy25osti/95002.pdf": DocDate("2025-09-09", "pdf_moddate"),
        "assets/files/env_roof.pdf": DocDate("2026-01-21", "pdf_moddate"),
        "docs/upgrade_measures/ltg_led.md": DocDate("2026-03-09", "git_commit"),
    }

    cw = build_crosswalk(csv_path, refs, RELEASE, dates)
    by_id = {m["measure_id"]: m for m in cw["measures"]}

    assert by_id["hvac_0001"]["date_last_updated"] == "2025-09-09"
    assert by_id["hvac_0001"]["date_last_updated_source"] == "pdf_moddate"
    assert by_id["env_0002"]["date_last_updated"] == "2026-01-21"
    # index-only measure (no CSV row) is dated on the same footing as a joined one
    assert by_id["ltg_0003"]["date_last_updated"] == "2026-03-09"
    assert by_id["ltg_0003"]["date_last_updated_source"] == "git_commit"


def test_undocumented_measures_are_undated_not_backfilled(tmp_path):
    """A measure with no documentation has no document date; the release date is not a proxy."""
    csv_path = tmp_path / "crosswalk.csv"
    csv_path.write_text(CSV, encoding="utf-8")
    refs = parse_index(INDEX_MD, INDEX_PATH)

    cw = build_crosswalk(csv_path, refs, RELEASE, {})
    by_id = {m["measure_id"]: m for m in cw["measures"]}

    for mid in ("dr_0005", "dr_0006", "xyz_0009"):
        assert by_id[mid]["date_last_updated"] is None
        # never a date without the source that established it, or the reverse
        assert by_id[mid]["date_last_updated_source"] is None


def test_dates_are_optional_so_the_join_stands_alone(tmp_path):
    """The fields are always present, so a consumer never has to probe for them."""
    csv_path = tmp_path / "crosswalk.csv"
    csv_path.write_text(CSV, encoding="utf-8")

    cw = build_crosswalk(csv_path, parse_index(INDEX_MD, INDEX_PATH), RELEASE)

    assert all("date_last_updated" in m for m in cw["measures"])
    assert all(m["date_last_updated"] is None for m in cw["measures"])


def test_release_columns_found_however_the_release_id_orders_its_parts():
    """The CSV names its columns 2025_comstock_amy2018_release_3; our id says
    comstock_amy2018_2025_release_3. Same release, different order — match on year + number."""
    fields = list(CSV.split("\n")[0].split(","))

    assert _release_columns(fields, "comstock_amy2018_2025_release_3") == (
        "2025_comstock_amy2018_release_3_upgrade_id",
        "2025_comstock_amy2018_release_3_upgrade_name",
    )
    # the pre-OEDI tag form still resolves, so an older release stays buildable
    assert _release_columns(fields, "2025-3") == (
        "2025_comstock_amy2018_release_3_upgrade_id",
        "2025_comstock_amy2018_release_3_upgrade_name",
    )


def test_release_id_without_a_year_and_number_matches_no_column():
    """No silent wrong column: an id that encodes neither yields nothing to join on."""
    fields = list(CSV.split("\n")[0].split(","))
    assert _release_columns(fields, "comstock_amy2018_latest") == (None, None)


def test_rows_locate_their_document_in_the_corpus(tmp_path):
    """corpus_path and doc_url let a consumer with the crosswalk alone open the file or send
    a reader to the publication; any URL spelling the index uses resolves to the one doc."""
    csv_path = tmp_path / "crosswalk.csv"
    csv_path.write_text(CSV, encoding="utf-8")
    refs = parse_index(INDEX_MD, INDEX_PATH)
    osti = {"corpus_path": "upgrade_measures/measure_pdfs/95002.md",
            "doc_url": "https://docs.nlr.gov/docs/fy25osti/95002.pdf"}
    docs = {
        "https://docs.nlr.gov/docs/fy25osti/95002.pdf": osti,
        "https://www.nlr.gov/docs/fy25osti/95002.pdf": osti,  # alias spelling, same doc
        "assets/files/env_roof.pdf": {
            "corpus_path": "upgrade_measures/unpublished_docs/upgrade_measures/env_roof.md",
            "doc_url": "https://natlabrockies.github.io/ComStock.github.io/assets/files/env_roof.pdf"},
        "docs/upgrade_measures/ltg_led.md": {
            "corpus_path": "upgrade_measures/unpublished_docs/upgrade_measures/ltg_led.md",
            "doc_url": "https://natlabrockies.github.io/ComStock.github.io/docs/upgrade_measures/ltg_led.html"},
    }

    cw = build_crosswalk(csv_path, refs, RELEASE, docs=docs)
    by_id = {m["measure_id"]: m for m in cw["measures"]}

    assert by_id["hvac_0001"]["corpus_path"] == "upgrade_measures/measure_pdfs/95002.md"
    assert by_id["hvac_0001"]["doc_url"] == "https://docs.nlr.gov/docs/fy25osti/95002.pdf"
    assert by_id["env_0002"]["corpus_path"].endswith("/env_roof.md")
    assert by_id["ltg_0003"]["doc_url"].endswith("/ltg_led.html")  # index-only row located too
    for gap in ("dr_0005", "dr_0006", "xyz_0009"):
        assert by_id[gap]["corpus_path"] is None and by_id[gap]["doc_url"] is None
    assert all("corpus_path" in m and "doc_url" in m for m in cw["measures"])
    assert "deprecated" not in cw  # doc_target was dropped at -v2
    assert all("doc_target" not in m for m in cw["measures"])
