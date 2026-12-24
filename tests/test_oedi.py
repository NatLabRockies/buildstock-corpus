"""OEDI data lake files as corpus documents (extract/oedi.py).

The data lake publishes, beside the data, the files that say how to read it: READMEs, a
data dictionary, an enumeration dictionary, the upgrade lookup. They become documents so a
reader can answer "what does this column mean" and "where is the county file" from the
corpus alone. What these tests pin: nothing the file says is dropped or reworded, a
dictionary entry is one paragraph the chunker never has to cut, and every example path in
the folder listing is a key the bucket returned.
"""

from __future__ import annotations

import json

from buildstock_corpus.chunk import heading_matches
from buildstock_corpus.extract import oedi as O

BASE = "https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/eulp/2025/comstock_amy2018_release_3/"

DICT_TSV = (
    "# standardized 2026-01-01\n"
    "field_name\tfield_location\tdata_type\tunits\tfield_description\tallowable_enumerations\t"
    "in_full_metadata_file\tin_basic_metadata_file\n"
    "bldg_id\tmetadata\tinteger\tn/a\tThe building's id.\tn/a\ttrue\ttrue\n"
    "weight\tmetadata\tfloat\tn/a\tBuildings this model represents.\tn/a\ttrue\ttrue\n"
    "in.state\tmetadata\tstring\tn/a\tState | two letters.\tAK|AL\ttrue\ttrue\n"
    "in.vintage\tmetadata\tstring\tn/a\tYear built.\tn/a\ttrue\tfalse\n"
    "out.electricity.total.energy_consumption..kwh\tmetadata\tfloat\tkwh\tAnnual electricity.\tn/a\ttrue\ttrue\n"
    "out.electricity.cooling.energy_consumption..kwh\tmetadata\tfloat\tkwh\tCooling electricity.\tn/a\ttrue\tfalse\n"
    "calc.weighted.sqft\tmetadata\tfloat\tft2\tWeighted floor area.\tn/a\ttrue\tfalse\n"
)

ENUM_TSV = (
    "metadata_column\tenumeration\tenumeration_description\n"
    "in.hvac_system_type\tPSZ-AC with gas coil\tPackaged single zone, gas heat.\n"
    "in.hvac_system_type\tVAV chiller\tVariable air volume with a chiller.\n"
    "in.vintage\tBefore 1946\tBuilt before 1946.\n"
)


def _heads(body: str) -> list[str]:
    return [m.group(0) for _, m in heading_matches(body.splitlines())]


def test_folder_label_names_a_release_as_the_data_lake_does():
    assert O.folder_label(BASE) == "2025/comstock_amy2018_release_3"
    assert O.folder_label("https://x.s3.amazonaws.com/a/end-use-load-profiles/") == "end-use-load-profiles"


def test_markdown_loses_comments_and_gains_absolute_links_outside_code():
    text = (
        "# README\r\n\r\n<!-- authoring note -->\r\n"
        "See [the catalog](catalog.json), [issues](../KNOWN_ISSUES.md \"known\"),\n"
        "[top](#readme), [site](https://example.org/x) and [mail](mailto:a@b.org).\n\n"
        "```python\nlink = '[x](catalog.json)'\n# not a heading\n```\n"
    )
    body = O.clean_oedi_markdown(text, BASE + "README.md")
    assert "authoring note" not in body and "\r" not in body
    assert f"[the catalog]({BASE}catalog.json)" in body
    assert '[issues](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/eulp/2025/KNOWN_ISSUES.md "known")' in body
    assert "[top](#readme), [site](https://example.org/x) and [mail](mailto:a@b.org)." in body
    assert "link = '[x](catalog.json)'" in body  # code is left as written
    assert _heads(body) == ["# README"]


def test_tsv_is_read_by_header_name_and_comment_lines_are_kept_apart():
    comments, header, rows = O.read_tsv(DICT_TSV)
    assert comments == ["# standardized 2026-01-01"]
    assert header[0] == "field_name" and len(header) == 8
    assert [r["field_name"] for r in rows][:3] == ["bldg_id", "weight", "in.state"]
    # a pipe or a quote in a cell is data, not syntax
    assert rows[2]["field_description"] == "State | two letters."
    _, _, quoted = O.read_tsv('a\tb\n"x\ty"\n')
    assert quoted == [{"a": '"x', "b": 'y"'}]


def test_data_dictionary_is_one_paragraph_per_column_grouped_by_prefix():
    body = O.render_tsv(DICT_TSV, "Data dictionary", "data_dictionary.tsv")
    assert _heads(body) == [
        "# Data dictionary",
        "## Columns without a prefix",
        "## in.*",
        "## out.electricity.*",
        "## calc.weighted.*",
    ]
    paragraphs = body.split("\n\n")
    # every column of the file is an entry of its own, spelled as in the data
    for name in ("bldg_id", "weight", "in.state", "in.vintage", "calc.weighted.sqft",
                 "out.electricity.total.energy_consumption..kwh",
                 "out.electricity.cooling.energy_consumption..kwh"):
        assert len([p for p in paragraphs if p.startswith(f"`{name}` (")]) == 1, name
    assert (
        "`weight` (data type: float; units: n/a; in_basic_metadata_file: true): "
        "Buildings this model represents."
    ) in paragraphs
    # enumerations only where the file lists some, and the description's own pipe survives
    assert (
        "`in.state` (data type: string; units: n/a; in_basic_metadata_file: true): "
        "State | two letters.\nAllowable enumerations: `AK|AL`"
    ) in paragraphs
    assert body.count("Allowable enumerations:") == 1
    # a field that is the same for every column is said once, not per entry
    assert "`field_location` is `metadata` for every column" in body
    assert "`in_full_metadata_file` is `true` for every column" in body
    assert "field_location: metadata" not in body
    assert "The file opens with this comment line: `# standardized 2026-01-01`" in body
    assert "2 columns with no `in.`, `out.` or `calc.` prefix." in body
    assert "1 column whose name starts with `calc.weighted.`." in body


def test_a_family_of_one_level_names_is_one_group_not_one_per_column():
    # The 2026 ComStock dictionary has 39 `applicability.<measure>` columns. Filed by their
    # first two name parts each would be a heading, and a section file, of its own.
    head = "field_name\tdata_type\tunits\tfield_description\tallowable_enumerations\n"
    rows = [
        "bldg_id\tinteger\tn/a\tBuilding id.\tn/a",
        "applicability.light_led\tboolean\tn/a\tLED measure applicable.\tn/a",
        "applicability.hvac_dcv\tboolean\tn/a\tDCV measure applicable.\tn/a",
        "applicability.add_pvwatts\tboolean\tn/a\tPV measure applicable.\tn/a",
        "calc.segment\tstring\tn/a\tSegment.\tn/a",
        "calc.weighted.sqft\tfloat\tft2\tWeighted area.\tn/a",
        "out.electricity.total.energy_consumption..kwh\tfloat\tkwh\tTotal.\tn/a",
    ]
    body = O.render_tsv(head + "\n".join(rows) + "\n", "Data dictionary", "data_dictionary.tsv")
    assert _heads(body) == [
        "# Data dictionary",
        "## Columns without a prefix",
        "## applicability.*",
        # one deeper name in the family keeps its two-part groups
        "## calc.segment.*",
        "## calc.weighted.*",
        "## out.electricity.*",
    ]
    assert "3 columns whose name starts with `applicability.`." in body
    paragraphs = body.split("\n\n")
    for name in ("applicability.light_led", "applicability.hvac_dcv", "applicability.add_pvwatts"):
        assert len([p for p in paragraphs if p.startswith(f"`{name}` (")]) == 1, name
    assert O._one_group_families(["in.a.b", "in.c", "x.y", "x.z", "plain"]) == {"in", "x"}


def test_enumeration_dictionary_is_one_heading_per_column():
    body = O.render_tsv(ENUM_TSV, "Enumerations", "enumeration_dictionary.tsv")
    assert _heads(body) == ["# Enumerations", "## in.hvac_system_type", "## in.vintage"]
    assert "3 values of 2 columns" in body
    assert "2 values of `in.hvac_system_type`." in body and "1 value of `in.vintage`." in body
    assert "`PSZ-AC with gas coil`: Packaged single zone, gas heat." in body.strip().split("\n\n")
    assert "`Before 1946`: Built before 1946." in body.strip().split("\n\n")


def test_other_tsv_is_a_table_with_pipes_escaped():
    body = O.render_tsv("a\tb\n1\tx|y\n", "Other", "other.tsv")
    assert "`other.tsv`, 1 row, as published." in body
    assert "| a | b |\n| --- | --- |\n| 1 | x\\|y |" in body


def test_upgrades_lookup_is_a_table_in_the_files_order():
    text = json.dumps({"0": "Baseline", "10": "Heat Pump RTU", "2": "LED | Lighting"})
    body = O.render_json(text, "Upgrade ids", "upgrades_lookup.json")
    assert "`upgrades_lookup.json`: 3 entries" in body
    rows = [ln for ln in body.splitlines() if ln.startswith("| ")]
    assert rows == [
        "| Upgrade id | Upgrade name |",
        "| --- | --- |",
        "| 0 | Baseline |",
        "| 10 | Heat Pump RTU |",
        "| 2 | LED \\| Lighting |",
    ]


def test_other_json_is_kept_as_json():
    body = O.render_json('{"a": [1, 2]}', "Other", "other.json")
    assert "```json\n{\n  \"a\": [\n    1,\n    2\n  ]\n}\n```" in body


# --- folder listing ---------------------------------------------------------------------

LISTING = {
    "schema": 1,
    "listed": "2026-12-23",
    "base_url": BASE,
    "list_url": "https://oedi-data-lake.s3.amazonaws.com/?list-type=2&delimiter=/&prefix=nrel-pds-building-stock/eulp/2025/comstock_amy2018_release_3/",
    "limits": {"pages_per_folder": 5, "entries_per_page": 1000, "named_folders_walked": 16},
    "list_requests": 6,
    "tree": {
        "path": "",
        "files": {
            "count": 1, "complete": True, "kinds": {".md": 1},
            "examples": [{"key": "README.md", "bytes": 14461, "last_modified": "2026-01-02"}],
        },
        "folder_names": ["timeseries_aggregates", "weather"],
        "folders": [
            {
                "path": "timeseries_aggregates/",
                "files": {"count": 0, "complete": True, "kinds": {}, "examples": []},
                "folder_names": ["by_state"],
                "folders": [{
                    "path": "timeseries_aggregates/by_state/",
                    "files": {"count": 0, "complete": True, "kinds": {}, "examples": []},
                    "partition": {"name": "upgrade", "count": 66, "complete": True,
                                  "first_values": ["0", "1", "10", "11"], "last_value": "9",
                                  "walked_value": "0"},
                    "folders": [{
                        "path": "timeseries_aggregates/by_state/upgrade=0/",
                        "files": {"count": 0, "complete": True, "kinds": {}, "examples": []},
                        "partition": {"name": "state", "count": 2, "complete": True,
                                      "first_values": ["AK", "AL"], "last_value": None,
                                      "walked_value": "AK"},
                        "folders": [{
                            "path": "timeseries_aggregates/by_state/upgrade=0/state=AK/",
                            "files": {
                                "count": 2, "complete": True, "kinds": {".csv": 2},
                                "examples": [
                                    {"key": "timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-grocery.csv",
                                     "bytes": 9735085, "last_modified": "2026-01-02"},
                                    {"key": "timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-hospital.csv",
                                     "bytes": 9935102, "last_modified": "2026-01-02"},
                                ],
                            },
                        }],
                    }],
                }],
            },
            {
                "path": "weather/",
                "files": {
                    "count": 5000, "complete": False, "kinds": {".csv": 5000},
                    "examples": [{"key": "weather/G0100010_2018.csv", "bytes": 1500000,
                                  "last_modified": "2026-01-02"}],
                },
            },
        ],
    },
}


def test_folder_listing_has_a_heading_per_folder_and_real_example_paths():
    body = O.render_folder_listing(LISTING, "Folder structure")
    assert _heads(body) == [
        "# Folder structure",
        "## Files at the top level",
        "## timeseries_aggregates/",
        "### timeseries_aggregates/by_state/",
        "## weather/",
    ]
    assert "2026-12-23" in body  # a listing is a statement about the day it was made
    assert "- Files in the release folder: 1 (all `.md`)." in body
    assert "- Path pattern: `timeseries_aggregates/by_state/upgrade=<upgrade>/state=<state>/`" in body
    assert "- Partition `upgrade=`: 66 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`." in body
    assert "Partition `state=` in `timeseries_aggregates/by_state/upgrade=0/`: 2 values: `AK`, `AL`." in body
    # an example is a whole key and the URL it is served at
    key = "timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-grocery.csv"
    assert f"`{key}` (9,735,085 bytes, 9.3 MB), at <{BASE}{key}>" in body
    assert "`up0-ak-hospital.csv` (9,935,102 bytes, 9.5 MB)" in body
    # a count the walk stopped short of is a lower bound, and says so
    assert "5,000+" in body


def test_every_path_in_the_listing_came_from_the_bucket():
    body = O.render_folder_listing(LISTING, "Folder structure")
    known = {"README.md", "weather/G0100010_2018.csv",
             "timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-grocery.csv",
             "timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-hospital.csv"}
    for line in body.splitlines():
        if ">" in line and f"<{BASE}" in line:
            key = line.split(f"<{BASE}", 1)[1].split(">", 1)[0]
            assert key in known or key == "", key  # "" is the release folder itself


# --- documents --------------------------------------------------------------------------


def _state(tmp_path):
    raw = tmp_path / "oedi" / "oedi_release"
    raw.mkdir(parents=True)
    (raw / "README.md").write_text("# ComStock release\n\nSee [dict](data_dictionary.tsv).\n", encoding="utf-8")
    (raw / "data_dictionary.tsv").write_text(DICT_TSV, encoding="utf-8")
    (raw / "upgrades_lookup.json").write_text('{"0": "Baseline"}', encoding="utf-8")
    (raw / "folder_structure.json").write_text(json.dumps(LISTING), encoding="utf-8")

    def rec(path, **more):
        return {"path": path, "sha256": "x", "bytes": 1,
                "source_url": f"{BASE}{path}?versionId=v1", "publication_url": f"{BASE}{path}",
                "last_modified": "2026-01-02", **more}

    state = {
        "type": "oedi", "clone": None, "base_url": BASE,
        "inputs": [
            rec("README.md"), rec("data_dictionary.tsv"), rec("upgrades_lookup.json"),
            rec("folder_structure.json", generated="bucket walk", last_modified="2026-12-23"),
        ],
        "missing": [],
    }
    return raw, state


def test_load_oedi_docs_makes_one_dated_document_per_fetched_file(tmp_path):
    raw, state = _state(tmp_path)
    docs, warnings = O.load_oedi_docs(raw, state, "comstock", "rel", "oedi_release")
    assert warnings == []
    assert [d.source_path for d in docs] == [
        "README.md", "data_dictionary.tsv", "upgrades_lookup.json", "folder_structure.json"]
    assert {d.source_type for d in docs} == {"oedi"}
    assert {d.source_id for d in docs} == {"oedi_release"}
    by = {d.source_path: d for d in docs}
    assert by["README.md"].title == "ComStock release"
    assert f"[dict]({BASE}data_dictionary.tsv)" in by["README.md"].body
    assert "2025/comstock_amy2018_release_3" in by["data_dictionary.tsv"].title
    assert by["data_dictionary.tsv"].body.startswith(f"# {by['data_dictionary.tsv'].title}\n")
    assert by["README.md"].extra == {
        "date_last_updated": "2026-01-02", "date_last_updated_source": "s3_last_modified"}
    assert by["folder_structure.json"].extra == {
        "date_last_updated": "2026-12-23", "date_last_updated_source": "bucket_listing"}


def test_a_file_that_cannot_be_rendered_is_a_warning_not_a_crash(tmp_path):
    raw, state = _state(tmp_path)
    (raw / "upgrades_lookup.json").write_text("{not json", encoding="utf-8")
    docs, warnings = O.load_oedi_docs(raw, state, "comstock", "rel", "oedi_release")
    assert "upgrades_lookup.json" not in [d.source_path for d in docs]
    assert len(docs) == 3
    assert any(w.startswith("upgrades_lookup.json: could not be rendered") for w in warnings)
