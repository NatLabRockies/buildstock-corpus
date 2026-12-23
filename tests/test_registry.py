"""The source registry is where a source declares the publication status all its documents
share. A latex/markdown source without one, or with a value outside the vocabulary, is a
registry error at load time, before any build; a measures source must not declare one,
because it derives status per document from the index page's links.
"""

from __future__ import annotations

import textwrap

import pytest

import buildstock_corpus.registry as R

RELEASE = "comstock_amy2018_2025_release_3"

BASE = textwrap.dedent(
    f"""\
    product: comstock
    release: "{RELEASE}"
    sources:
      - id: technical_reference
        type: latex
        repo: https://example.org/ComStock.git
        git_ref: "2025-3"
        doc_glob: "documentation/**/*.tex"
        latex_main: "documentation/reference_doc/main.tex"
        {{latex_status}}
        {{latex_link}}
      - id: upgrade_measures
        type: measures
        repo: https://example.org/ComStock.github.io.git
        git_ref: "2025_3"
        index_page: "docs/upgrade_measures/upgrade_measures.md"
        internal_dir: "docs/upgrade_measures"
        crosswalk_csv: "assets/files/crosswalk.csv"
        {{measures_status}}
        {{measures_link}}
    """
)


def _registry(
    tmp_path,
    monkeypatch,
    latex_status="status: site_page",
    measures_status="",
    latex_link="publication_url: https://example.org/site/assets/files/ref_2025_3.pdf",
    measures_link="site_url: https://example.org/site",
):
    path = tmp_path / "sources.yaml"
    path.write_text(
        BASE.format(
            latex_status=latex_status, measures_status=measures_status,
            latex_link=latex_link, measures_link=measures_link,
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(R, "sources_file", lambda p, r: path)
    return R.load_registry("comstock", RELEASE)


def test_publication_links_are_loaded(tmp_path, monkeypatch):
    reg = _registry(tmp_path, monkeypatch)
    assert reg.by_id("technical_reference").publication_url.endswith("ref_2025_3.pdf")
    assert reg.by_id("upgrade_measures").site_url == "https://example.org/site"


def test_latex_source_without_publication_url_is_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="technical_reference.*publication_url"):
        _registry(tmp_path, monkeypatch, latex_link="")


def test_site_source_without_site_url_is_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="upgrade_measures.*site_url"):
        _registry(tmp_path, monkeypatch, measures_link="")


def test_relative_or_http_links_are_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="absolute https"):
        _registry(tmp_path, monkeypatch, measures_link="site_url: http://example.org/site")
    with pytest.raises(ValueError, match="absolute https"):
        _registry(tmp_path, monkeypatch, latex_link="publication_url: assets/files/ref.pdf")


def test_source_status_is_loaded(tmp_path, monkeypatch):
    reg = _registry(tmp_path, monkeypatch)
    assert reg.by_id("technical_reference").status == "site_page"
    assert reg.by_id("upgrade_measures").status is None  # derived per document


def test_latex_source_without_status_is_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="technical_reference.*status"):
        _registry(tmp_path, monkeypatch, latex_status="")


def test_status_outside_the_vocabulary_is_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="'draft_pdf'"):
        _registry(tmp_path, monkeypatch, latex_status="status: draft_pdf")


def test_measures_source_must_not_declare_a_status(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="upgrade_measures.*must not set status"):
        _registry(tmp_path, monkeypatch, measures_status="status: site_page")


def test_the_real_registry_loads():
    """The checked-in registry for this release must satisfy its own rules."""
    reg = R.load_registry("comstock", RELEASE)
    assert reg.by_id("technical_reference").status == "site_page"
    assert reg.by_id("github_site").status == "site_page"
    assert reg.by_id("upgrade_measures").status is None
    # The two site-served measure PDFs land beside the site-served measure pages.
    remap = reg.by_id("upgrade_measures").output_remap
    assert remap["assets/files"] == remap["docs/upgrade_measures"]
    # Both site-backed sources name the same live site; the reference chapters name one PDF.
    site = reg.by_id("github_site").site_url
    assert site == reg.by_id("upgrade_measures").site_url == "https://natlabrockies.github.io/ComStock.github.io"
    assert reg.by_id("technical_reference").publication_url == (
        f"{site}/assets/files/comstock_reference_documentation_2025_3.pdf"
    )


def test_canonical_and_exclude_urls_are_loaded_and_checked(tmp_path, monkeypatch):
    reg = _registry(
        tmp_path, monkeypatch,
        measures_link=(
            "site_url: https://example.org/site\n"
            "    canonical_urls:\n"
            '      "https://www.example.org/a.pdf": "https://docs.example.org/a.pdf"\n'
            "    exclude_urls:\n"
            "      - https://www.example.org/slides.pdf"
        ),
    )
    um = reg.by_id("upgrade_measures")
    assert um.canonical_urls == {"https://www.example.org/a.pdf": "https://docs.example.org/a.pdf"}
    assert um.exclude_urls == ["https://www.example.org/slides.pdf"]


def test_canonical_url_chains_and_self_maps_are_rejected(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="not itself an alias"):
        _registry(tmp_path, monkeypatch, measures_link=(
            "site_url: https://example.org/site\n"
            "    canonical_urls:\n"
            '      "https://a.example.org/x.pdf": "https://b.example.org/x.pdf"\n'
            '      "https://b.example.org/x.pdf": "https://c.example.org/x.pdf"'
        ))


def test_exclude_urls_must_be_absolute_https(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="exclude_urls.*absolute https"):
        _registry(tmp_path, monkeypatch, measures_link=(
            "site_url: https://example.org/site\n"
            "    exclude_urls:\n"
            "      - assets/files/slides.pdf"
        ))


def test_the_real_registry_excludes_the_four_webinar_decks_and_canonicalises_92504():
    um = R.load_registry("comstock", RELEASE).by_id("upgrade_measures")
    assert sorted(u.rsplit("/", 1)[-1] for u in um.exclude_urls) == ["85853.pdf", "87746.pdf", "89653.pdf", "92766.pdf"]
    assert um.canonical_urls == {
        "https://www.nlr.gov/docs/fy26osti/92504.pdf": "https://docs.nlr.gov/docs/fy26osti/92504.pdf"
    }


# --- per-product knobs (R1.1 of PLAN-resstock.md) --------------------------------------------
#
# ResStock's measures are all external OSTI reports (no site-rendered pages, no crosswalk
# CSV; the upgrade map is OEDI's upgrades_lookup.json) and its ids are plain numbers; its
# LaTeX project keeps the bibliography and figures under other names. The registry has to
# accept that shape without the ComStock one changing meaning.

RESSTOCK_RELEASE = "resstock_amy2018_2025_release_1"

RESSTOCK = textwrap.dedent(
    f"""\
    product: resstock
    release: "{RESSTOCK_RELEASE}"
    sources:
      - id: technical_reference
        type: latex
        repo: https://example.org/resstock.git
        git_ref: "2025_Release_1_upgrades_29_to_32"
        doc_glob: "docs/technical_reference_guide/**/*.tex"
        latex_main: "docs/technical_reference_guide/ResStockTechnicalReferenceGuide.tex"
        {{latex_extra}}
        status: site_page
        publication_url: https://example.org/site/assets/trd/trg_2025_1.pdf
      - id: upgrade_measures
        type: measures
        repo: https://example.org/ResStock.github.io.git
        git_ref: "main"
        index_page: "docs/upgrade_measures.md"
        {{measures_extra}}
        site_url: https://example.org/site
    """
)


def _resstock_registry(
    tmp_path, monkeypatch,
    latex_extra='bibliography: "files/refs.bib"\n    images_dir: images',
    measures_extra=(
        "upgrades_lookup_url: https://example.org/oedi/upgrades_lookup.json\n"
        r"    measure_id_pattern: '^\d+$'  # single-quoted: YAML double quotes eat \d"
    ),
):
    path = tmp_path / "sources.yaml"
    path.write_text(
        RESSTOCK.format(latex_extra=latex_extra, measures_extra=measures_extra), encoding="utf-8"
    )
    monkeypatch.setattr(R, "sources_file", lambda p, r: path)
    return R.load_registry("resstock", RESSTOCK_RELEASE)


def test_resstock_shaped_registry_loads(tmp_path, monkeypatch):
    reg = _resstock_registry(tmp_path, monkeypatch)
    um = reg.by_id("upgrade_measures")
    assert um.internal_dir is None and um.crosswalk_csv is None
    assert um.upgrades_lookup_url == "https://example.org/oedi/upgrades_lookup.json"
    assert um.measure_id_pattern == r"^\d+$"
    tr = reg.by_id("technical_reference")
    assert (tr.bibliography, tr.images_dir) == ("files/refs.bib", "images")


def test_defaults_are_the_comstock_values(tmp_path, monkeypatch):
    """A registry that never heard of the new fields keeps meaning what it did."""
    reg = _registry(tmp_path, monkeypatch)
    um = reg.by_id("upgrade_measures")
    assert um.measure_id_pattern == R.DEFAULT_MEASURE_ID_PATTERN == r"[a-z]+_\d+"
    assert um.upgrades_lookup_url is None
    tr = reg.by_id("technical_reference")
    assert (tr.bibliography, tr.images_dir) == ("bibliography.bib", "figures")
    real = R.load_registry("comstock", RELEASE)
    assert real.by_id("upgrade_measures").crosswalk_csv  # the CSV route, unchanged
    assert real.by_id("technical_reference").images_dir == "figures"


def test_measures_source_needs_one_upgrade_map(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="crosswalk_csv.*or upgrades_lookup_url"):
        _resstock_registry(tmp_path, monkeypatch, measures_extra="")


def test_upgrades_lookup_url_must_be_absolute_https(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="upgrades_lookup_url must be an absolute https"):
        _resstock_registry(
            tmp_path, monkeypatch, measures_extra="upgrades_lookup_url: oedi/upgrades_lookup.json"
        )


def test_measure_id_pattern_must_be_a_valid_regex(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="measure_id_pattern.*not a valid regex"):
        _resstock_registry(
            tmp_path, monkeypatch,
            measures_extra=(
                "upgrades_lookup_url: https://example.org/oedi/upgrades_lookup.json\n"
                '    measure_id_pattern: "[0-9"'
            ),
        )


def test_latex_bibliography_and_images_dir_stay_inside_the_project(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="images_dir must be a relative path"):
        _resstock_registry(tmp_path, monkeypatch, latex_extra="images_dir: /images")
    with pytest.raises(ValueError, match="bibliography must be a relative path"):
        _resstock_registry(tmp_path, monkeypatch, latex_extra='bibliography: "../refs.bib"')


# --- the checked-in ResStock registry (R2.1 of PLAN-resstock.md) ---------------------------


def test_checked_in_resstock_registry_records_the_plan_decisions():
    """The real sources/ file loads and says what D1, D2 and D6 decided."""
    reg = R.load_registry("resstock", RESSTOCK_RELEASE)
    assert [s.id for s in reg.sources] == ["technical_reference", "github_site", "upgrade_measures"]

    tr = reg.by_id("technical_reference")
    assert tr.git_ref == "2025_Release_1_upgrades_29_to_32"  # D1: the frozen release tag
    assert (tr.bibliography, tr.images_dir) == ("files/refs.bib", "images")
    assert tr.status == "site_page"

    site = reg.by_id("github_site")
    assert site.exclude_globs == ["docs/upgrade_measures.md"]

    um = reg.by_id("upgrade_measures")
    assert um.index_page == "docs/upgrade_measures.md"
    assert (um.internal_dir, um.crosswalk_csv) == (None, None)  # every measure is an OSTI report
    assert um.upgrades_lookup_url.endswith("/2025/resstock_amy2018_release_1/upgrades_lookup.json")
    assert um.measure_id_pattern == r"^\d+$"  # D2: the table's numbers
    assert um.pdf_table_mode == "accurate"  # D5
    # ComStock chose accurate too (2026-11-10), for builds after -v3
    assert R.load_registry("comstock", RELEASE).by_id("upgrade_measures").pdf_table_mode == "accurate"
    # D6: every www.nlr.gov link maps to the same path on docs.nlr.gov
    assert len(um.canonical_urls) == 7
    for alias, canonical in um.canonical_urls.items():
        assert alias.startswith("https://www.nlr.gov/docs/")
        assert canonical == alias.replace("://www.nlr.gov/", "://docs.nlr.gov/")


def test_pdf_table_mode_must_be_fast_or_accurate(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="pdf_table_mode must be one of"):
        _resstock_registry(
            tmp_path, monkeypatch,
            measures_extra=(
                "upgrades_lookup_url: https://example.org/oedi/upgrades_lookup.json\n"
                "    pdf_table_mode: thorough"
            ),
        )


# --- oedi sources: files read from the data lake, nothing cloned ---------------------------

OEDI = textwrap.dedent(
    f"""\
    product: comstock
    release: "{RELEASE}"
    sources:
      - id: oedi_release
        type: oedi
        {{body}}
    """
)

OEDI_OK = (
    "status: dataset_file\n"
    "    base_url: https://bucket.s3.amazonaws.com/eulp/2025/comstock_amy2018_release_3/\n"
    "    files: [README.md, data_dictionary.tsv, upgrades_lookup.json]\n"
    "    folder_listing: folder_structure.json\n"
    "    browse_url: https://data.openei.org/s3_viewer?bucket=bucket&prefix=eulp%2F"
)


def _oedi_registry(tmp_path, monkeypatch, body=OEDI_OK):
    path = tmp_path / "sources.yaml"
    path.write_text(OEDI.format(body=body), encoding="utf-8")
    monkeypatch.setattr(R, "sources_file", lambda p, r: path)
    return R.load_registry("comstock", RELEASE)


def test_oedi_source_loads_without_a_repo(tmp_path, monkeypatch):
    src = _oedi_registry(tmp_path, monkeypatch).by_id("oedi_release")
    assert (src.repo, src.git_ref) == ("", "")
    assert src.status == "dataset_file"
    assert src.files == ["README.md", "data_dictionary.tsv", "upgrades_lookup.json"]
    assert src.folder_listing == "folder_structure.json"
    assert src.base_url.endswith("/comstock_amy2018_release_3/")


@pytest.mark.parametrize(
    "old, new, message",
    [
        ("status: dataset_file", "status: dataset", "status 'dataset' must be one of"),
        ("status: dataset_file\n    ", "", "status None must be one of"),
        ("release_3/\n", "release_3\n", "base_url must be an absolute https URL of a bucket folder"),
        ("https://bucket", "http://bucket", "base_url must be an absolute https URL"),
        ("release_3/\n", "release_3/?versionId=1\n", "base_url must"),
        ("README.md,", "../README.md,", "must be a relative path under base_url"),
        ("README.md,", "README.pdf,", "cannot convert 'README.pdf'"),
        ("README.md,", "README.md, README.tsv,", "two entries share one output name"),
        ("folder_listing: folder_structure.json", "folder_listing: listing/tree.json",
         "folder_listing must be a .json file name"),
        ("    browse_url: https://data.openei.org/s3_viewer?bucket=bucket&prefix=eulp%2F", "",
         "a folder_listing needs browse_url"),
        ("status: dataset_file", "status: dataset_file\n    repo: https://example.org/x.git",
         "must not set repo or git_ref"),
    ],
)
def test_oedi_source_mistakes_are_rejected_at_load(tmp_path, monkeypatch, old, new, message):
    assert old in OEDI_OK
    with pytest.raises(ValueError, match=message):
        _oedi_registry(tmp_path, monkeypatch, body=OEDI_OK.replace(old, new))


def test_oedi_source_needs_something_to_read(tmp_path, monkeypatch):
    body = "status: dataset_file\n    base_url: https://bucket.s3.amazonaws.com/eulp/"
    with pytest.raises(ValueError, match="names no files and no folder_listing"):
        _oedi_registry(tmp_path, monkeypatch, body=body)


def test_a_cloned_source_still_needs_its_repo_and_ref(tmp_path, monkeypatch):
    body = "type: markdown\n    doc_glob: 'docs/**/*.md'\n    status: site_page\n    site_url: https://example.org/site"
    path = tmp_path / "sources.yaml"
    path.write_text(OEDI.format(body=body).replace("    type: oedi\n", "", 1), encoding="utf-8")
    monkeypatch.setattr(R, "sources_file", lambda p, r: path)
    with pytest.raises(ValueError, match="needs a repo and a git_ref"):
        R.load_registry("comstock", RELEASE)


def test_the_real_comstock_registry_reads_the_data_lake_at_two_levels():
    reg = R.load_registry("comstock", RELEASE)
    lake, release = reg.by_id("oedi_data_lake"), reg.by_id("oedi_release")
    assert lake.status == release.status == "dataset_file"
    # The release folder sits under the data lake folder, named as OEDI names this release.
    assert release.base_url == lake.base_url + "2025/comstock_amy2018_release_3/"
    assert lake.base_url.startswith("https://oedi-data-lake.s3.amazonaws.com/")
    assert "README.md" in lake.files and "README.md" in release.files
    assert {"data_dictionary.tsv", "enumeration_dictionary.tsv", "upgrades_lookup.json"} <= set(release.files)
    assert release.folder_listing == "folder_structure.json" and lake.folder_listing is None
