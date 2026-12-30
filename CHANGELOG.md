# Changelog

One entry per corpus build that is tagged. Tags are named `<release id>-v<N>` after the
dataset release the build documents, and never move. Two products share this file
(ComStock and ResStock), each with its own tags; a product's newest tag is its topmost
entry. A tag is the record of its own release folder: read a folder at its own tag (a tag
older than a folder does not contain it). Entries list documents added, removed
or changed (by input hash), overlays changed, and tooling changes that alter output.
`bsc changelog --from <tag>` computes the document-level part from two manifests, telling a
document re-rendered by a tooling change (body hash moved) from one merely re-stamped with
the new version, and `--append` inserts it here; the bullets saying *why* documents were
re-rendered are written by hand above it.

## comstock_amy2018_2026_release_1-v1 — 2026-12-29

First tagged build of ComStock's 2026 dataset release, `comstock_amy2018_2026_release_1`:
137 documents, 69 measures (61 documented, 8 tracked gaps), 8,966 chunks, 2,390 section
files. It is a new release folder, so there is no earlier tag of it to diff against: this
entry is the notes below and the document list. It also takes in the entry that stood here
as "Unreleased — tooling for the next release" (PR #86), because this is the first build
made with that tooling.

ComStock 2025 release 3 gets no `-v4` (owner decision, 2026-12-24: the 2026 dataset release
is out). Its folder is unchanged and stays at `comstock_amy2018_2025_release_3-v3`.
ResStock's files are unchanged; its tag is still `resstock_amy2018_2025_release_1-v1`.

### Sources

- **Reference documentation**, 19 chapters, from LaTeX in `NatLabRockies/ComStock` at tag
  `2026-1` (commit `59c1110`), status `site_page`. Its publication URL is the PDF the
  ComStock site serves, `comstock_reference_documentation_2026_1.pdf`. The PDF was not
  compared with the LaTeX at the tag.
- **ComStock site**, 51 pages, from `NatLabRockies/ComStock.github.io` at `main` (commit
  `13449c6`, 2026-12-29), status `site_page`. The 40 pages of 2025 release 3 `-v3` are all
  still there, and 11 are new:
  - the ComStock Comparison Dashboard explanation and the ComStock Building Counts
    explanation;
  - the BuildStock Rate Impact Calculator how-to guide and its installation page;
  - seven known-issue pages: retail choice electricity bills (2024 release 1 through 2026
    release 1), supply fan motor efficiency (2025 release 3), building weights (2025
    releases 1, 2 and 3), package applicability columns (pkg_0008, pkg_0010, pkg_0011),
    and three for 2026 release 1 (cluster ID and name mismatch, humidification
    electricity, school setpoint schedules).
- **Upgrade-measure documentation**, 59 documents for 61 of the 69 measures: 48 OSTI
  reports (`osti_pdf`), and 5 PDFs and 6 measure pages that the site serves (`site_page`).
  The measure list is the site's `measure_name_crosswalk_2026_1.csv`. Of the 61 documented
  measures, 50 are documented by an OSTI report and 11 by the site.
- **OEDI data lake**, 8 documents, status `dataset_file`: the first tagged build with
  them. See "New source type" below.

### What differs from 2025 release 3

- **Upgrade ids are this release's.** 61 of the 65 measures that both releases have carry
  a different upgrade id here. Do not carry an upgrade id from one release to the other;
  use the measure id.
- **Four new measures, none with documentation yet**: hvac_0032, hvac_0033, hvac_0034 and
  ref_0001. With hvac_0021, dr_0009, dr_0010 and dr_0011 that makes eight tracked gaps
  (four at `-v3`).
- **pkg_0012 is documented by an OSTI report.** The measures page links Photovoltaics With
  40% Rooftop Coverage With Roof Insulation as report 99409 (`measure_pdfs/99409.pdf`,
  `osti_pdf`, 26 pages) where `-v3` had a draft PDF served by the site (`site_page`, 24
  pages).
- **19 more documents**: the 11 site pages and the 8 data lake documents (118 at `-v3`).
- **The measure PDFs are converted in docling's ACCURATE table mode**, and the reference
  chapters and site pages are built with the extractor changes listed under "What changed
  in documents carried over" below.

### New source type: files on the OEDI data lake (status `dataset_file`)

The purpose is that data-access questions (what a column means, which file holds a state or
a county, which upgrade id is which measure) can be answered from the corpus alone.

A registry source of `type: oedi` reads files from the public bucket `oedi-data-lake`;
nothing is cloned. It takes a `base_url`, the `files` to read (`.md`, `.tsv` or `.json`),
and optionally a `folder_listing` with a `browse_url`: a document `bsc fetch` generates from
a walk of the release's folder. Each document's `source_url` carries the S3 version id its
bytes were served under, so the link returns the same text after the file is replaced; its
`publication_url` is the plain address a reader opens.

The two sources of this release (8 documents, 596 chunks):

- `oedi_data_lake` — the collection-level files, which cover every ComStock and ResStock
  release on the data lake: `README.md` (28 KB as markdown), `AGENT_GUIDE.md` (24 KB, how
  object keys are built) and `KNOWN_ISSUES.md` (44 KB).
- `oedi_release` — the release's own folder, `2026/comstock_amy2018_release_1`:
  - `README.md` (41 KB).
  - `data_dictionary.tsv` (334 KB as markdown): all 1,332 columns of the metadata and annual
    results files, one paragraph per column with its data type, units, description and
    allowable enumerations, in the file's own words. Columns are grouped under 23 headings
    by the start of their name (`in.*`, `out.electricity.*`, `calc.weighted.*`, ...), and
    each heading is its own section file; the largest, `out.emissions.*`, is 95 KB, the
    next two (`out.params.*`, `calc.weighted.*`) 54 KB and 42 KB. The 39
    `applicability.<measure>` columns, one per measure, are one group: a family whose every
    column is `family.name`, with nothing after it, is filed under one heading the way
    `in.*` is.
  - `enumeration_dictionary.tsv` (58 KB): 592 values of 49 columns, one heading per column.
  - `upgrades_lookup.json` (5 KB): the 70 upgrade ids and names (the baseline and 69
    upgrades), as a table.
  - `folder_structure.json` (35 KB): generated by `bsc fetch` from a walk of the bucket on
    2026-12-29, not published by OEDI. The release's folder tree, with a path pattern per
    folder (`.../by_state/upgrade=<upgrade>/state=<state>/`), how many values each partition
    has, and real example keys with sizes for every kind of file. Every key in it was
    returned by the bucket on the date the document states.

Files are transcribed as published, in the data lake's own words, including where its
wording differs from the reference documentation.

The registry of 2025 release 3 also lists two such sources, written as the worked example
for this one. No tagged build of that release contains them.

### The FAQ is addressable by question

A page written as an HTML accordion, as the ComStock site's `docs/faq.md` is, is unfolded:
each question becomes a heading (H3) under its topic (H2) with its answer as clean markdown
beneath it. That page has 47 questions under 5 topics here, 54 headings where `-v3` has 7;
`sections.json` gives each question the line range of its answer, and a chunk is filed
under its own question. ResStock's FAQ already had this shape (its `<details>` blocks were
unfolded for `-v1`).

### New status value: `dataset_file`

For a file published beside the data on the data lake: no OSTI number, not on the product's
site, replaceable in place. Cited like a site page (publication URL plus corpus version);
see `AGENTS.md` § Citing. The owner confirmed the name on 2026-12-24. The 8 data lake
documents of this build are the first to carry it.

### Tooling

- `bsc fetch --source <id>` fetches the named sources and leaves every other source's
  hashes and every clone as `fetch_state.json` recorded them. A full `bsc fetch` is still
  not the way to add a source to a built release: it moves the site clone.
- A line starting with `#` inside a fenced code block is no longer read as a heading by the
  chunker or by `sections.json`. The data lake's README and known-issues file have such
  lines; no document of 2025 release 3 or of ResStock does, so no existing file changes.
- PDF extraction refuses an unfinished conversion. docling returns a document even when
  single pages fail, and the extractor used to cache it as the whole report. It now raises
  unless docling's status is `success` and its error list is empty, naming the PDF, the
  status and the pages, and caches nothing. Conversions already in `.cache/pdf_md/` are not
  checked again.
- ComStock now has two registered releases, so `--product comstock` alone no longer
  selects one: every `bsc` command for ComStock names `--release` as well.

### Tables and figures

57 overlay sidecars, the ones of 2025 release 3 with their pins derived again where the
extractor's output changed. `bsc validate` re-verifies all of it from the files in a clone.

- **58 tables hand-authored** (60 at `-v3`), **3 extracted tables recorded correct**
  (`checked:` entries, new for ComStock), **861 figures described** (as at `-v3`) and
  **1 text repair** (2 at `-v3`).
- **`measure_pdfs/96598.yaml`** (Upgrade Envelope to Latest Code): Tables 5, 6, 10 and 12
  are still wrong under ACCURATE mode and are pinned to the grids it emits; the captions of
  Tables 5, 10 and 12 have no table beneath them, and their grids sit under the next
  table's caption. Tables 11 and 13 are now right (every value under the right label; the
  header is flattened) and moved from replaced to `checked:`.
- **`measure_pdfs/99409.yaml`** (the PV report, pkg_0012): written for the draft and pinned
  again against the published report on 2026-12-29, each grid compared with the PDF's text
  layer and a render of its page. Tables 1 and 2 are replaced, as they were for the draft.
  Table 8 is replaced too: FAST mode had it right for the draft, and ACCURATE mode
  displaces two cells. Table 5 is right under ACCURATE mode, which
  carries the zone 1 column FAST mode dropped, and is recorded under `checked:`. The six
  figures are redrawn bitmaps with the same numbers; their descriptions are unchanged. The
  text repair written for the draft (a heading the published report does not have) is
  retired.
- **The other tables of the measure PDFs are unchecked.** ComStock's overlays cover tables
  that were missing and the ones above; no other table of the 53 measure PDFs is recorded
  as compared with its page. ACCURATE mode changes every grid, and Table 8 above shows that
  it can break a table FAST mode had right without anything reporting it. Whether ComStock
  checks every table, as ResStock's did (`overlays/README.md`, "Checking every table and
  figure: the ResStock method"), is open.

### What changed in documents carried over

What a reader comparing a document with its 2025 release 3 `-v3` copy will see, apart from
changes in the source itself.

- **Measure PDFs are converted again.** The registry has asked since 2026-11-10 for
  docling's ACCURATE table mode, and the extractor changes listed under ResStock `-v1`
  ("Extractor changes that also reach ComStock at its next build") apply for the first
  time. Converting the 53 measure PDFs took several hours on a laptop (2026-12-23); this
  build reused those conversions and converted only 99409. Run one converter at a time:
  with two at once memory ran out and three reports (89239, 89341, "Dim Lighting During
  Peak Hours") lost pages without an error, the case the refusal above now catches.
  - Tables are laid out by ACCURATE mode, so most grids differ from `-v3` in how cells are
    merged and padded. The 59 measure documents are 2.9% larger in bytes overall and are
    cut into 6,969 chunks (6,823 at `-v3`); 96598 went from 260 KB to 357 KB and is the
    largest of them.
  - A hyphen printed at a line end is kept: `DE-AC36`, which read `DEAC36` in 13 documents
    at `-v3`, and report numbers such as `NREL/TP-5500-95004`, which read `NREL/TP5500...`
    in five.
- **Site pages with `<details>` blocks become headings**, with the content beneath as
  markdown, the way ResStock's pages are. Four pages besides the FAQ: `docs/publications.md`
  (3 section files where `-v3` has one), `docs/resources/resources.md`,
  `docs/resources/how_to_guides/aws_athena_queries.md` (each of the four example prompts is
  an H2 with its own section file) and
  `docs/resources/explanations/utility_bills_emissions_known_issue.md` (the affected-field
  lists are markdown lists).
- **Reference chapters.** In `3_sampling.tex` and `5_outputs.tex`, three tables read from
  `tables/*.tex` name the file they came from (`data-source`), where one did at `-v3`; those
  of `6_AppendixA.tex` already did. In `4_9_hvac.tex` the table of HVAC system type by
  building type is not part of the document: the LaTeX source comments out its
  `\input{tables/hvac_system_types.tex}` ("Decided not to show this table"), and `-v3`
  included it in error.

### Known gaps and limits

- **Eight measures have no documentation**: dr_0009, dr_0010, dr_0011, hvac_0021,
  hvac_0032, hvac_0033, hvac_0034 and ref_0001. The map lists them.
- **Slide decks are not corpus documents.** The four release-webinar decks the measures
  page links at OSTI are excluded by the registry, as before (owner decision, 2026-10-07).
  The 2026 Release 1 slides are a PDF the site serves, linked outside the measures table,
  and are not read.
- **Four files in the release's data lake folder are not read**: `README.pdf`,
  `citation.txt`, `manifest.json` and `measure_name_crosswalk.csv` (the same bytes as the
  site's `measure_name_crosswalk_2026_1.csv`, which the build does read). The source type
  takes `.md`, `.tsv` and `.json`, and `manifest.json` has not been tried.
- **Report 99409 as printed.** Its cover and suggested citation say "With New Roof" where
  the body and Table 1 say "With Roof Insulation"; the corpus keeps both. Two lines of
  Table 1's last cell also stand as loose text below the restored table.
- **The unchecked tables**, under "Tables and figures" above.

### Documents

- `technical_reference/documentation/reference_doc/0_1_exec_summary.tex` — Executive Summary
- `technical_reference/documentation/reference_doc/0_2_acknowledgements.tex` — Acknowledgements
- `technical_reference/documentation/reference_doc/0_3_acronyms.tex` — List of Acronyms
- `technical_reference/documentation/reference_doc/1_introduction.tex` — Introduction
- `technical_reference/documentation/reference_doc/2_workflow.tex` — ComStock Workflow
- `technical_reference/documentation/reference_doc/3_sampling.tex` — Building Characteristic Sampling
- `technical_reference/documentation/reference_doc/4_1_introduction.tex` — ComStock Building Models
- `technical_reference/documentation/reference_doc/4_2_meta.tex` — Location, Type, Age, Space Programming, Energy Code, and Change Over Time
- `technical_reference/documentation/reference_doc/4_3_occupancy.tex` — Hours of Operation and Occupancy
- `technical_reference/documentation/reference_doc/4_4_geometry.tex` — Geometry
- `technical_reference/documentation/reference_doc/4_5_envelope.tex` — Envelope
- `technical_reference/documentation/reference_doc/4_6_lighting.tex` — Lighting
- `technical_reference/documentation/reference_doc/4_7_plug_and_process.tex` — Plug and Process Loads
- `technical_reference/documentation/reference_doc/4_8_service_water_heating.tex` — Service Water Heating
- `technical_reference/documentation/reference_doc/4_9_hvac.tex` — Heating, Ventilating, Air Conditioning, and Refrigeration
- `technical_reference/documentation/reference_doc/4_10_simulation_settings.tex` — Simulation Settings
- `technical_reference/documentation/reference_doc/5_outputs.tex` — ComStock Outputs
- `technical_reference/documentation/reference_doc/6_AppendixA.tex` — 6_AppendixA
- `technical_reference/documentation/reference_doc/7_AppendixB.tex` — 7_AppendixB
- `github_site/docs/citation.md` — Citation and Data Attribution
- `github_site/docs/contact.md` — Contact
- `github_site/docs/data.md` — Data
- `github_site/docs/faq.md` — FAQ
- `github_site/docs/for_developers/bric_installation.md` — BuildStock Rate Impact Calculator Installation
- `github_site/docs/for_developers/for_developers.md` — For Developers
- `github_site/docs/for_state_local/for_state_local.md` — For State and Local Government Users
- `github_site/docs/for_state_local/segmentation.md` — Building Segmentation Analysis
- `github_site/docs/projects/euss/euss.md` — End-Use Savings Shapes (EUSS)
- `github_site/docs/projects/euss/euss_rnd1.md` — EUSS Round 1
- `github_site/docs/projects/euss/euss_rnd2.md` — EUSS Round 2
- `github_site/docs/publications.md` — Publications
- `github_site/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md` — Underestimated Electricity Bills in Retail Choice States in ComStock
- `github_site/docs/resources/explanations/2025_release_2_hi_known_issue.md` — Hawaii AMY2012 Weather Files in ComStock 2025 Release 2
- `github_site/docs/resources/explanations/2025_release_2_packages_known_issue.md` — Geothermal Heat Pump and Demand Flexibility Package Naming in ComStock 2025 Release 2
- `github_site/docs/resources/explanations/2025_release_3_ca_swh_known_issue.md` — California Service Water Heating in ComStock 2025 Release 3
- `github_site/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md` — Supply Fan Motor Efficiency in Older HVAC Systems in ComStock 2025 Release 3
- `github_site/docs/resources/explanations/2025_release_3_packages_known_issue.md` — Heat Pump and Envelope Package Naming in ComStock 2025 Release 3
- `github_site/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md` — Overstated Building Weights in ComStock 2025 Releases 1, 2, and 3
- `github_site/docs/resources/explanations/aggregate_file_discrepancy_known_issue.md` — Metadata and Annual Results Aggregate File Discrepancy in 2024 Release 2
- `github_site/docs/resources/explanations/building_type_crosswalks.md` — Building Type Crosswalks
- `github_site/docs/resources/explanations/building_types_not_included.md` — Building Types Not Included in ComStock
- `github_site/docs/resources/explanations/california_known_issues.md` — California Model Known Issues
- `github_site/docs/resources/explanations/cluster_definition_mismatch_known_issue.md` — Cluster ID and Name Mismatch in 100 Counties in ComStock 2026 Release 1
- `github_site/docs/resources/explanations/combining_measure_results.md` — Combining Measure Results
- `github_site/docs/resources/explanations/comparison_dashboard.md` — ComStock Comparison Dashboard
- `github_site/docs/resources/explanations/component_loads.md` — Component Loads Data and Analysis
- `github_site/docs/resources/explanations/comstock_building_counts.md` — ComStock Building Counts
- `github_site/docs/resources/explanations/comstock_calibration.md` — ComStock Calibration, Validation, and Uncertainty
- `github_site/docs/resources/explanations/costing_analysis.md` — Cost Analysis
- `github_site/docs/resources/explanations/gas_consumption_underrepresented.md` — Gas Consumption Underrepresented
- `github_site/docs/resources/explanations/hospital_modeling.md` — ComStock Hospital Modeling
- `github_site/docs/resources/explanations/humidification_electricity_known_issue.md` — Humidification Electricity Missing from End Use Columns in ComStock 2026 Release 1
- `github_site/docs/resources/explanations/new_sampling_method.md` — New ComStock Sampling Method
- `github_site/docs/resources/explanations/package_applicability_columns_known_issue.md` — Package Applicability Columns for Upgrade Packages pkg_0008, pkg_0010, pkg_0011 in ComStock
- `github_site/docs/resources/explanations/reference_geographic_codes.md` — Geographic Fields and Codes
- `github_site/docs/resources/explanations/sample_size_considerations.md` — Sample Size Considerations
- `github_site/docs/resources/explanations/sampling_and_weighting.md` — Sampling and Weighting in ComStock
- `github_site/docs/resources/explanations/school_setpoint_schedules_known_issue.md` — School HVAC Setpoint Schedules Do Not Follow the School Calendar in ComStock 2026 Release 1
- `github_site/docs/resources/explanations/utility_bills_emissions_known_issue.md` — Utility Bills and Emissions in ComStock 2024 Release 2
- `github_site/docs/resources/how_to_guides/aws_athena_queries.md` — AWS Athena Queries
- `github_site/docs/resources/how_to_guides/basic_stock_characterization_workbook.md` — Basic Stock Characterization Workbook
- `github_site/docs/resources/how_to_guides/bric_rate_impact_calculator.md` — BuildStock Rate Impact Calculator
- `github_site/docs/resources/how_to_guides/characteristics_dashboard.md` — Building Characterization Dashboard
- `github_site/docs/resources/how_to_guides/example_scripts.md` — Access the ComStock Datasets Programmatically
- `github_site/docs/resources/how_to_guides/impact_workbook.md` — Building Stock Characterization and Upgrades Impact Workbook
- `github_site/docs/resources/how_to_guides/puma_level_analysis.md` — City-level Analysis
- `github_site/docs/resources/references/comstock.md` — ComStock
- `github_site/docs/resources/resources.md` — Resources
- `github_site/docs/resources/tutorials/join_geospatial_data.md` — Joining External Geospatial Data
- `github_site/docs/resources/tutorials/local_segmentation_study.md` — Using Local Data in a ComStock Analysis
- `upgrade_measures/docs/upgrade_measures/env_ext_secondary_window.md` — Secondary Window System
- `upgrade_measures/docs/upgrade_measures/env_ext_wall_insulation.md` — Exterior Wall Insulation
- `upgrade_measures/docs/upgrade_measures/env_ext_window_replacement.md` — Window Replacement
- `upgrade_measures/docs/upgrade_measures/env_roof_insulation.md` — Roof Insulation
- `upgrade_measures/docs/upgrade_measures/env_window_film.md` — Window Film
- `upgrade_measures/docs/upgrade_measures/hvac_doas_mshp.md` — DOAS with Mini Split Heat Pumps
- `upgrade_measures/measure_pdfs/95002.pdf` — Reduced Thermostat Setbacks for Heat Pumps
- `upgrade_measures/measure_pdfs/95003.pdf` — Chiller Replacement
- `upgrade_measures/measure_pdfs/95004.pdf` — Photovoltaics With 40% Rooftop Coverage
- `upgrade_measures/measure_pdfs/95005.pdf` — Geothermal Heat Pumps + High-Efficiency Envelope Package
- `upgrade_measures/measure_pdfs/95006.pdf` — Standard Performance Heat Pump Rooftop Unit with New Windows
- `upgrade_measures/measure_pdfs/95009.pdf` — Geothermal Heat Pumps + High-Efficiency Envelope + LED Lighting Package
- `upgrade_measures/measure_pdfs/95014.pdf` — Condensing Gas Boilers
- `upgrade_measures/measure_pdfs/95015.pdf` — Electric Resistance Boilers
- `upgrade_measures/measure_pdfs/95119.pdf` — Laboratory-Informed Modeling of Standard Performance Heat Pump Rooftop Units
- `upgrade_measures/measure_pdfs/92504.pdf` — Thermostat and Lighting Control for Load Shedding
- `upgrade_measures/measure_pdfs/95013.pdf` — Thermostat and Lighting Control for Load Shedding + Photovoltaics With 40% Rooftop Coverage
- `upgrade_measures/measure_pdfs/96597.pdf` — Lighting Controls
- `upgrade_measures/measure_pdfs/96598.pdf` — Upgrade Envelope to Latest Code
- `upgrade_measures/measure_pdfs/98223.pdf` — Variable Speed Pumps
- `upgrade_measures/measure_pdfs/98224.pdf` — High-Efficiency Rooftop Unit
- `upgrade_measures/measure_pdfs/98345.pdf` — Fan Static Pressure Reset for Multizone VAV Systems
- `upgrade_measures/measure_pdfs/98346.pdf` — Thermostat Setbacks During Unoccupied Periods
- `upgrade_measures/measure_pdfs/99409.pdf` — Photovoltaics With 40% Rooftop Coverage With Roof Insulation
- `upgrade_measures/measure_pdfs/86100.pdf` — LED Lighting
- `upgrade_measures/measure_pdfs/86103.pdf` — VRF Heat Recovery with DOAS
- `upgrade_measures/measure_pdfs/86105.pdf` — Economizers
- `upgrade_measures/measure_pdfs/86199.pdf` — Air-Source Heat Pump Boiler
- `upgrade_measures/measure_pdfs/86585.pdf` — Heat Pump RTU
- `upgrade_measures/measure_pdfs/86599.pdf` — Wall and Roof Insulation and New Windows
- `upgrade_measures/measure_pdfs/86601.pdf` — LED Lighting, HP-RTU and ASHP-Boiler
- `upgrade_measures/measure_pdfs/86602.pdf` — Wall and Roof Insulation, New Windows, LED Lighting, HP-RTU and ASHP-Boiler
- `upgrade_measures/measure_pdfs/86897.pdf` — Demand Control Ventilation
- `upgrade_measures/measure_pdfs/87536.pdf` — Air-Source Heat Pump Boiler and Natural Gas Boiler Backup
- `upgrade_measures/measure_pdfs/87542.pdf` — Exhaust Air Heat/Energy Recovery
- `upgrade_measures/measure_pdfs/87570.pdf` — Heat Pump RTU with Original Fuel Backup
- `upgrade_measures/measure_pdfs/89040.pdf` — Variable Refrigerant Flow With 25% Upsizing Allowance for Heating
- `upgrade_measures/measure_pdfs/89117.pdf` — Advanced Rooftop Unit Control
- `upgrade_measures/measure_pdfs/89120.pdf` — Improved Fan Scheduling and Control of Outdoor Air During Unoccupied Periods
- `upgrade_measures/measure_pdfs/89128.pdf` — HP-RTU + ASHP Boiler + Demand Control Ventilation + Heat/Energy Recovery + Economizers
- `upgrade_measures/measure_pdfs/89130.pdf` — Electric Cooking Equipment
- `upgrade_measures/measure_pdfs/89131.pdf` — Packaged Water-to-Air Geothermal Heat Pump
- `upgrade_measures/measure_pdfs/89132.pdf` — Ground-Coupled Console Water-to-Air Heat Pump
- `upgrade_measures/measure_pdfs/89133.pdf` — Comprehensive Geothermal Heat Pump Package, Hydronic GHP, Packaged GHP, or Console GHP
- `upgrade_measures/measure_pdfs/89239.pdf` — Central Ground-Source Water-to-Water Heat Pump
- `upgrade_measures/measure_pdfs/89340.pdf` — Thermostat Control for Load Shedding
- `upgrade_measures/measure_pdfs/89341.pdf` — Thermostat Control for Load Shifting
- `upgrade_measures/measure_pdfs/89343.pdf` — End-Use Savings Shapes Measure Documentation:
- `upgrade_measures/measure_pdfs/89481.pdf` — Heat Pump RTU with Exhaust Air Energy Recovery
- `upgrade_measures/measure_pdfs/89042.pdf` — Heat Pump Rooftop Units With Standard Performance
- `upgrade_measures/measure_pdfs/89126.pdf` — LED Lighting, Standard Performance HP-RTU and ASHP-Boiler
- `upgrade_measures/measure_pdfs/92546.pdf` — Ideal Thermal Air Loads
- `upgrade_measures/measure_pdfs/92618.pdf` — Standard Performance Heat Pump Rooftop Unit with New Roof
- `upgrade_measures/measure_pdfs/92502.pdf` — Lighting Control for Load Shedding
- `upgrade_measures/assets/files/ComStock Measure Doc_Dim Lighting During Peak Hours.pdf` — Dim Lighting During Peak Hours
- `upgrade_measures/assets/files/ComStock Measure Doc_HP RTU Higher Compressor Lockout.pdf` — Heat Pump Rooftop Units With Higher Compressor Lockout Temperature for Heating
- `upgrade_measures/assets/files/ComStock Measure Doc_Lighting Control for Emission Reduction.pdf` — Lighting Control for Emission Reduction
- `upgrade_measures/assets/files/ComStock Measure Doc_Low Priority Device Switching During Peak Hours.pdf` — Low Priority Device Switching During Peak Hours
- `upgrade_measures/assets/files/ComStock Measure Doc_PV with Battery Storage.pdf` — Photovoltaics With 40% Rooftop Coverage and Battery Storage
- `oedi_data_lake/README.md` — End Use Load Profiles for the U.S. Building Stock
- `oedi_data_lake/AGENT_GUIDE.md` — Agent Guide: End Use Load Profiles for the U.S. Building Stock
- `oedi_data_lake/KNOWN_ISSUES.md` — Known Issues
- `oedi_release/README.md` — README: ComStock 2026 Release 1
- `oedi_release/data_dictionary.tsv` — Data dictionary (data_dictionary.tsv) of 2026/comstock_amy2018_release_1
- `oedi_release/enumeration_dictionary.tsv` — Enumeration dictionary (enumeration_dictionary.tsv) of 2026/comstock_amy2018_release_1
- `oedi_release/upgrades_lookup.json` — Upgrades lookup (upgrades_lookup.json) of 2026/comstock_amy2018_release_1
- `oedi_release/folder_structure.json` — Folder structure and example file paths of 2026/comstock_amy2018_release_1 on the OEDI data lake

## resstock_amy2018_2025_release_1-v1 — 2026-11-12

First tagged ResStock build, and the corpus's second product. Documents ResStock dataset
release `resstock_amy2018_2025_release_1` (the AMY2012 dataset of the same release shares
this documentation and is not built twice): 62 documents, 32 measures (all 32 documented,
no tracked gap), 4,183 chunks, 1,147 section files. There is no earlier ResStock tag to
diff against, so this entry is the document list and the notes below. The plan and every
step's record are in `PLAN-resstock.md`. ComStock's files are unchanged by this tag; its
current tag is still `comstock_amy2018_2025_release_3-v3`.

### Sources

- **Technical reference guide**, 7 chapters, from LaTeX in `NatLabRockies/resstock` at tag
  `2025_Release_1_upgrades_29_to_32` (commit `3888e2f`), status `site_page`: the guide has
  no OSTI number, and its publication URL is the PDF the ResStock site serves. That PDF
  (October 2025) was built from a later, untagged state of the same source, so the two can
  differ in places; the map says so under "About this release". Chapters the main file
  comments out, and the appendix of option tables that chapter 3 already inlines, are not
  converted.
- **ResStock site**, 27 pages, from `NatLabRockies/ResStock.github.io` (commit `696c020`),
  status `site_page`.
- **Upgrade-measure reports**, 28 PDFs covering all 32 measures (measures 24 to 28 share
  report 93846), status `osti_pdf`. The eight links the site spells `www.nlr.gov` are
  recorded under `docs.nlr.gov`, so every OSTI URL has one spelling. Upgrade names come from
  OEDI's `upgrades_lookup.json`; measure ids are the numbers `1` to `32`.

### Tables and figures

Every table and figure in the 28 reports was compared with its PDF page before this tag.

- **105 tables hand-authored** in overlay sidecars: 63 transcribed or corrected because the
  extracted grid was wrong (merged or displaced rows, lost rows, a grid under the wrong
  caption, a URL or identifier broken by a line-wrap space), and 42 number grids that the
  reports show as pictures (heat pump performance maps in 95032, 95034, 95036 and 96826,
  6,457 values), read from the embedded images and checked by arithmetic and by surface fit.
- **136 extracted tables recorded correct** (`checked:` entries, each pinned to the PDF and
  to the table's fingerprint).
- **467 figures described** from the picture: 453 in the reports, 14 in the guide.
- **9 text repairs** to extracted text.
- `bsc validate` re-verifies all of the above from the files in a clone. The fidelity audit
  finds no orphaned table or figure caption in the reports. A second reader compared ten
  tables drawn at random with their pages; all matched.

### Extractor changes that also reach ComStock at its next build

None of these changes a ComStock file at this tag; ComStock's PDFs are re-converted when it
is next built.

- docling's table mode is chosen per source; ResStock uses ACCURATE, and ComStock moves to
  it at its next build.
- Page footnotes that sit under a table or figure are no longer dropped (22 restored in the
  ResStock reports; none was missing in ComStock).
- A hyphen printed at a line end is kept: 'Post-' / 'Retrofit' no longer becomes
  'PostRetrofit', and URLs broken after a hyphen resolve again (311 restored in the ResStock
  reports).
- Caption labels of appendix tables and figures (`Table A-2`) are recognized.
- The product must be named on the command line (`--product`), since two are registered.

### Known gaps and limits

- Two Jupyter notebook how-to guides on the site are not converted; the map lists them.
- 95032 Figure 2, a scanned manufacturer performance sheet, is described and not
  transcribed: its digits cannot be read reliably.
- Where a page prints an en dash between two numbers, the markdown can have a space before
  the dash and none after ('3 -5' for '3–5'); a search for '3-5' misses these.
- Inconsistencies inside the published documents are kept as printed; the sidecars and
  `PLAN-resstock.md` name them.

### Documents

- `technical_reference/docs/technical_reference_guide/1_Introduction.tex` — Introduction
- `technical_reference/docs/technical_reference_guide/2_ResStockStructureAndSampling.tex` — ResStock Workflow, Input Structure and Sampling
- `technical_reference/docs/technical_reference_guide/3a_ResStockInputs.tex` — Housing Characteristics and Inputs
- `technical_reference/docs/technical_reference_guide/3b_ResStockInputs_HVAC.tex` — HVAC
- `technical_reference/docs/technical_reference_guide/3c_ResStockInputs.tex` — Water Heating, Appliances, Lighting, Plug Loads, Electric Vehicles, Electrical Panels, Household Characteristics
- `technical_reference/docs/technical_reference_guide/5_ResStockOutputs.tex` — ResStock Outputs
- `technical_reference/docs/technical_reference_guide/6_PublicDataAccess.tex` — Public Data Access
- `github_site/docs/citation_data_attribution.md` — Citation and Data Attribution
- `github_site/docs/contact.md` — Contact
- `github_site/docs/data.md` — Data
- `github_site/docs/developers.md` — For Developers
- `github_site/docs/FAQ.md` — FAQ
- `github_site/docs/resources/explanations/Building_Types.md` — Building Types Not Included In ResStock
- `github_site/docs/resources/explanations/Considerations_for_ResStock_Calibration_and_Validation.md` — Considerations for ResStock Calibration and Validation
- `github_site/docs/resources/explanations/Geographic_Fields_and_Codes.md` — Geographic Fields and Codes
- `github_site/docs/resources/explanations/Individual_Measures_Not_Combined.md` — Why Individual ResStock Measures Should Not Be Combined
- `github_site/docs/resources/explanations/Issue_2024_2_Electricity_and_Energy_Bills.md` — ResStock 2024 Release 2 Electricity and Energy Bills
- `github_site/docs/resources/explanations/Issue_2024_2_Measure_Applicability.md` — ResStock 2024 Release 2 Measure Applicability
- `github_site/docs/resources/explanations/Issue_2025_1_Column_Applicability.md` — ResStock 2025 Release 1 Column Applicability
- `github_site/docs/resources/explanations/Issue_2025_1_Electric_Panel_Capacity.md` — ResStock 2025 Release 1 Electric Panel Capacity
- `github_site/docs/resources/explanations/Issue_Wall_Type_Especially_Maine.md` — Wall Type Issue, Especially in Maine
- `github_site/docs/resources/explanations/Monthly_Net_Electricity_Comparisons.md` — Monthly Net Electricity Comparisons between ResStock 2024 Release 2 data and 2018 861M data
- `github_site/docs/resources/explanations/Number_of_samples.md` — How Many Samples are Required for this Analysis?
- `github_site/docs/resources/explanations/One_Row_Data_House.md` — One Row of Data Is Not One Real House
- `github_site/docs/resources/explanations/PV_System_Assignment_and_Distributions.md` — PV System Assignment and Distributions
- `github_site/docs/resources/explanations/Quota_Based_Sampling.md` — Quota-Based Sampling and Implications
- `github_site/docs/resources/explanations/Summer_Peaking_CCHP.md` — Summer Peak Increase from Cold Climate Heat Pump in ResStock 2025 Release 1
- `github_site/docs/resources/explanations/Unmet_load_hours.md` — Unmet Load Hours
- `github_site/docs/resources/explanations/Wood_Stud_Depth.md` — Wood Stud Depth and Wall R-Value Calculations
- `github_site/docs/resources/how-to-guides/Analyze_housing_stock_programmatically.md` — Analyze Housing Stock Programmatically
- `github_site/docs/resources/how-to-guides/aws_athena_queries.md` — AWS Athena Queries
- `github_site/docs/resources/how-to-guides/Housing_Stock_Excel_Questions.md` — Analyze Your Housing Stock and Different What if Scenarios Using Excel
- `github_site/docs/resources/resources.md` — Resources
- `github_site/docs/resources/tutorials/Enough_Samples_Data_Viewer.md` — How To Use The Data Viewer With Enough Samples
- `upgrade_measures/measure_pdfs/93846.pdf` — HVAC Demand Flexibility with On-Peak Load Shedding of 2F offset
- `upgrade_measures/measure_pdfs/94459.pdf` — Electric Vehicle Adoption with Level 1 Charging
- `upgrade_measures/measure_pdfs/94460.pdf` — Electric Vehicle Adoption with Level 2 Charging
- `upgrade_measures/measure_pdfs/94461.pdf` — Efficient Electric Vehicle Adoption with Level 2 Charging
- `upgrade_measures/measure_pdfs/94463.pdf` — Electric Vehicle Adoption with Level 2 Charging and Demand Flexibility
- `upgrade_measures/measure_pdfs/94464.pdf` — Efficient Electric Vehicle Adoption with Level 2 Charging and Demand Flexibility
- `upgrade_measures/measure_pdfs/95035.pdf` — Residential Two-Stage Geothermal Heat Pump (4.0 COP, 20.5 EER) With Envelope Improvements and Advanced Air Sealing
- `upgrade_measures/measure_pdfs/96281.pdf` — Advanced Air Sealing with Drill-and-Fill Wall Insulation
- `upgrade_measures/measure_pdfs/96344.pdf` — Duct Sealing and Insulation
- `upgrade_measures/measure_pdfs/96347.pdf` — Advanced Air Sealing, Attic Floor Insulation, and Duct Sealing and Insulation
- `upgrade_measures/measure_pdfs/96349.pdf` — Advanced Air Sealing, Drill-and-Fill Wall Insulation, Attic Floor Insulation, and Duct Sealing and Insulation
- `upgrade_measures/measure_pdfs/96405.pdf` — EnergyStar Windows
- `upgrade_measures/measure_pdfs/96413.pdf` — Cold Climate Air-Source Heat Pump
- `upgrade_measures/measure_pdfs/96414.pdf` — Dual Fuel Heat Pump
- `upgrade_measures/measure_pdfs/96634.pdf` — Natural Gas Furnace 95% AFUE
- `upgrade_measures/measure_pdfs/96635.pdf` — Propane Furnace 95% AFUE and Fuel Oil Furnace 88% AFUE
- `upgrade_measures/measure_pdfs/96636.pdf` — Reference Space Heating and Air Conditioning Upgrade Circa 2025
- `upgrade_measures/measure_pdfs/96739.pdf` — Attic Floor Insulation
- `upgrade_measures/measure_pdfs/96826.pdf` — Heat Pump Water Heater
- `upgrade_measures/measure_pdfs/96827.pdf` — Natural Gas Water Heater
- `upgrade_measures/measure_pdfs/96738.pdf` — Advanced Air Sealing
- `upgrade_measures/measure_pdfs/95032.pdf` — Residential Single-Stage Geothermal Heat Pump (3.8 COP, 18.6 EER)
- `upgrade_measures/measure_pdfs/95034.pdf` — Residential Two-Stage Geothermal Heat Pump (4.0 COP, 20.5 EER)
- `upgrade_measures/measure_pdfs/95036.pdf` — Residential Variable-Speed Geothermal Heat Pump (4.4 COP, 30.9 EER)
- `upgrade_measures/measure_pdfs/99816.pdf` — Light Air Sealing
- `upgrade_measures/measure_pdfs/99818.pdf` — Light Air Sealing, Attic Floor Insulation, and Duct Sealing and Insulation
- `upgrade_measures/measure_pdfs/99819.pdf` — Residential Two-Stage Geothermal Heat Pump (4.0 COP, 20.5 EER) With Light Envelope Improvements
- `upgrade_measures/measure_pdfs/99820.pdf` — Residential Variable-Speed Geothermal Heat Pump (4.4 COP, 30.9 EER) with Light Envelope Improvements

## comstock_amy2018_2025_release_3-v3 — 2026-10-16

> **Known issue, found 2026-12-29, after this tag.** This release's `CORPUS_MAP.md`,
> `index.json` and `crosswalk.json` list four measures with another measure's upgrade id, at
> this tag and at `-v1` and `-v2`: env_0006 has 49 and is 53, hvac_0009 has 21 and is 19,
> pkg_0003 has 52 and is 56, pkg_0004 has 53 and is 57. The measure documents are not
> affected. The tag is not rebuilt; `AGENTS.md` on `main` has the details under "Known issue:
> four upgrade ids in ComStock 2025 release 3".

Changes since `comstock_amy2018_2025_release_3-v2` (corpus_version `comstock_amy2018_2025_release_3-v2`): 118 documents (+1), 65 measures (61 documented, 4 tracked gaps), 8,022 chunks (+74). 11 documents changed, 107 unchanged in content.

Branch `release-v3` (the release PR), after PRs #39 and #40 merged past the v2 tag. Documents
ComStock dataset release `comstock_amy2018_2025_release_3`: 118 documents, 65 measures
(61 documented, 4 tracked gaps), 8,022 chunks.

### Tooling and corpus changes, by hand

- **Why a v3 so soon after v2.** An acceptance test run from the ComStock website (the site
  now links agents to this corpus and tells them to pin the current tag) found that
  `llms.txt` promised every `index.json` row names its section files, but those fields were
  added to `index.json` by PR #40 (`index-sections`) after v2 was tagged. At v2 the "fetch
  `index.json`, then one section file" route was true on `main` and false at the tag. This
  build puts `sections_dir` and `section_files` in `index.json` at a tag.
- **One new measure document.** pkg_0012 (Photovoltaics With 40% Rooftop Coverage With Roof
  Insulation), posted to the ComStock site as a pre-publication PDF (status `site_page`,
  site PRs #205 and #206), with a new overlay sidecar: its six figures described to the W6
  standard, and its tables checked cell for cell against the PDF. Tables 4, 6, 7, 8 and 9
  extracted correctly; three did not and are superseded by transcriptions: Table 1 was split
  at a page break (rows lost, cell text shifted), Table 2's grid was emitted under the Table 3
  caption, and Table 5 lost its climate-zone-1 column (R-21). One text repair demotes the
  `## Applicability` heading docling made of a Table 1 row label.
- **`replaces.under_caption`** in overlay sidecars: when a pinned table fingerprint matches
  more than one extracted table (an executive summary repeating a results table value for
  value, as every measure report does; pkg_0012's Table 2 equals Table 8), the entry names the
  caption the misplaced grid sits under and the first table below it is the one replaced.
  Three tests; documented in `overlays/README.md`.
- **The site pin moved** from `3b69dec` to `2036a73` (site PR #208), which is why every
  github.io document's header and manifest row names the new commit, and why the nine
  overlay sidecars under `upgrade_measures/` were re-stamped with the new `source_url`
  (`scripts/stamp_overlay_links.py`): the "overlay changed" lines below are that re-stamp,
  not new transcriptions. `bsc fetch` does not advance a clone that is already on disk; the
  site clone was pulled forward by hand before the fetch (see PLAN-buildstock-corpus-handoff.md,
  Finding 4).
- **For Developers page** re-rendered from a revised upstream source (site PRs #207 and #208 added a
  section on the corpus).
- **One start order per reader type**, stated in the same words in `AGENTS.md` and `llms.txt`:
  with a clone, read `CORPUS_MAP.md` first; fetching URLs, fetch `index.json` first at a tag.
  Earlier `AGENTS.md` said the map and both `llms.txt` files said `index.json`.
- **PR #39 (`acceptance-34`)**, merged after v2: named the current tag in `AGENTS.md` and
  `README.md` and recorded the first acceptance run; no document output changed.
- **PR #40 (`index-sections`)**, merged after v2: `index.json` rows carry `sections_dir` and
  `section_files`; `index.json` grew from 78 KB to 157 KB raw (7 KB to 20 KB gzip-compressed).
  `llms.txt` and `AGENTS.md` give the new size.

### Documents, computed

<!-- Generated by `bsc changelog`. Document lines cite `source_id/source_path`; add the tooling notes (why documents were re-rendered) by hand above the list. -->

### Added

- `upgrade_measures/assets/files/ComStock Measure Doc_PV with Roof Insulation.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_PV with Roof Insulation.md` (site_page): Photovoltaics With 40% Rooftop Coverage With Roof Insulation — https://natlabrockies.github.io/ComStock.github.io/assets/files/ComStock%20Measure%20Doc_PV%20with%20Roof%20Insulation.pdf
- Measure `pkg_0012` is now documented (tracked gap closed).

### Changed

- `github_site/docs/for_developers/for_developers.md` → `github_site/docs/for_developers/for_developers.md` (site_page): For Developers — upstream source revised.
- `upgrade_measures/assets/files/ComStock Measure Doc_Dim Lighting During Peak Hours.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Dim Lighting During Peak Hours.md` (site_page): Dim Lighting During Peak Hours — overlay changed.
- `upgrade_measures/assets/files/ComStock Measure Doc_HP RTU Higher Compressor Lockout.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_HP RTU Higher Compressor Lockout.md` (site_page): Heat Pump Rooftop Units With Higher Compressor Lockout Temperature for Heating — overlay changed.
- `upgrade_measures/assets/files/ComStock Measure Doc_Lighting Control for Emission Reduction.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Lighting Control for Emission Reduction.md` (site_page): Lighting Control for Emission Reduction — overlay changed.
- `upgrade_measures/assets/files/ComStock Measure Doc_Low Priority Device Switching During Peak Hours.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Low Priority Device Switching During Peak Hours.md` (site_page): Low Priority Device Switching During Peak Hours — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_ext_secondary_window.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_ext_secondary_window.md` (site_page): Secondary Window System — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_ext_wall_insulation.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_ext_wall_insulation.md` (site_page): Exterior Wall Insulation — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_ext_window_replacement.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_ext_window_replacement.md` (site_page): Window Replacement — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_roof_insulation.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_roof_insulation.md` (site_page): Roof Insulation — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_window_film.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_window_film.md` (site_page): Window Film — overlay changed.

## comstock_amy2018_2025_release_3-v2 — 2026-10-16

Changes since `comstock_amy2018_2025_release_3-v1` (corpus_version `comstock_amy2018_2025_release_3-v1`): 117 documents (+3), 65 measures (60 documented, 5 tracked gaps), 7,948 chunks (+217). 74 documents changed, 43 unchanged in content.

Branches `stage-7-fetch`, `site-pdf-wordmark` and `stage-7-finish`, plus the eight tooling
branches merged between the two tags (PRs #25–#32, #34, #35 and the release PR). Documents
ComStock dataset release `comstock_amy2018_2025_release_3`: 117 documents, 65 measures
(60 documented, 5 tracked gaps), 7,948 chunks.

### Tooling and corpus changes, by hand

- **Three new measure documents.** dr_0004 (Lighting Control for Emission Reduction), dr_0007
  (Low Priority Device Switching During Peak Hours) and dr_0008 (Dim Lighting During Peak
  Hours), posted to the ComStock site as pre-publication PDFs (status `site_page`); 35 figure
  descriptions hand-authored for them to the W6 standard. Tracked gaps 8 → 5.
- **The ComStock site is read at `main`.** Its `2025_3` branch froze in July 2026; the commit
  fetched (`3b69dec`) is recorded in every github.io document's header and manifest row, so
  every one of those documents is re-stamped.
- **Section files per H2** (`sections/<source_id>/<document stem>/NN-slug.md`, 2,154 of them)
  and **per-document chunk files** (`chunks/<source_id>/<stem>.jsonl`) beside `chunks.jsonl`;
  `sections.json` names each section file. Every chunk carries `line_start`, `line_end` and
  `corpus_version`.
- **Table wrappers carry `data-source`** naming the LaTeX table file they were converted from.
- **Pandoc cross-references render as the target's quoted title** instead of an anchor, and
  heading levels are normalized; `bsc validate` fails on a surviving anchor.
- **Decorative leading images are omitted.** An OSTI report's cover grid and NREL wordmark,
  and a site-served PDF's ComStock wordmark and PRE-PUBLICATION stamp, are replaced by a
  one-line comment (W6.1; `decorative.py`, shared by build and validate). Figure 1 of the HP
  RTU Higher Compressor Lockout document, hidden by the first version of this rule, is
  visible again.
- **`body_sha256` on every manifest row** (the file minus its line-1 header), which is what
  lets `bsc changelog --from <tag>` tell a re-rendered document from a re-stamped one. The
  "64 documents re-rendered" line below is those two tooling changes (cross-references,
  decorative refs) and the section cut; no source text changed.
- **Crosswalk rows drop `doc_target`** and the top-level `deprecated` block; `corpus_path` and
  `doc_url` are the row's locations.
- **Overlays.** The seven sidecars whose `source_url` named the July commit are re-stamped
  (they had been skipped for one build). The four webinar-deck sidecars (85853, 87746, 89653,
  92766), unused since the registry excluded those decks at -v1, are deleted.
- **`bsc validate`** re-verifies overlay bitmaps past Windows MAX_PATH (35 images were reported
  unverifiable on Windows), and warns, without failing, when the Chroma index under `index/`
  is older than `chunks.jsonl` or holds a different record count.
- **`bsc changelog --from <tag> [--to <ref>] [--append] [--show <tag>]`** computes the
  document-level part of this entry from two manifests.
- **CI.** `ci.yml` runs tests and validate on Ubuntu and Windows on every push; `release.yml`
  cuts the GitHub Release from this entry when a `*_release_*-v*` tag passes both.

### Documents, computed

<!-- Generated by `bsc changelog`. Document lines cite `source_id/source_path`; add the tooling notes (why documents were re-rendered) by hand above the list. -->

### Added

- `upgrade_measures/assets/files/ComStock Measure Doc_Dim Lighting During Peak Hours.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Dim Lighting During Peak Hours.md` (site_page): Dim Lighting During Peak Hours — https://natlabrockies.github.io/ComStock.github.io/assets/files/ComStock%20Measure%20Doc_Dim%20Lighting%20During%20Peak%20Hours.pdf
- `upgrade_measures/assets/files/ComStock Measure Doc_Lighting Control for Emission Reduction.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Lighting Control for Emission Reduction.md` (site_page): Lighting Control for Emission Reduction — https://natlabrockies.github.io/ComStock.github.io/assets/files/ComStock%20Measure%20Doc_Lighting%20Control%20for%20Emission%20Reduction.pdf
- `upgrade_measures/assets/files/ComStock Measure Doc_Low Priority Device Switching During Peak Hours.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Low Priority Device Switching During Peak Hours.md` (site_page): Low Priority Device Switching During Peak Hours — https://natlabrockies.github.io/ComStock.github.io/assets/files/ComStock%20Measure%20Doc_Low%20Priority%20Device%20Switching%20During%20Peak%20Hours.pdf
- Measure `dr_0004` is now documented (tracked gap closed).
- Measure `dr_0007` is now documented (tracked gap closed).
- Measure `dr_0008` is now documented (tracked gap closed).

### Changed

- `github_site/docs/resources/resources.md` → `github_site/docs/resources/resources.md` (site_page): Resources — upstream source revised.
- `upgrade_measures/assets/files/ComStock Measure Doc_HP RTU Higher Compressor Lockout.pdf` → `upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_HP RTU Higher Compressor Lockout.md` (site_page): Heat Pump Rooftop Units With Higher Compressor Lockout Temperature for Heating — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_ext_secondary_window.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_ext_secondary_window.md` (site_page): Secondary Window System — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_ext_wall_insulation.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_ext_wall_insulation.md` (site_page): Exterior Wall Insulation — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_ext_window_replacement.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_ext_window_replacement.md` (site_page): Window Replacement — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_roof_insulation.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_roof_insulation.md` (site_page): Roof Insulation — overlay changed.
- `upgrade_measures/docs/upgrade_measures/env_window_film.md` → `upgrade_measures/unpublished_docs/upgrade_measures/env_window_film.md` (site_page): Window Film — overlay changed.
- 64 documents re-rendered from unchanged sources and overlays (tooling change; technical_reference 16, upgrade_measures 48).

## comstock_amy2018_2025_release_3-v1 — 2026-10-08

First tagged build. Branches `corpus-version` and `status-field`, stacked on `main` at
`887025c`. Documents ComStock dataset release `comstock_amy2018_2025_release_3`: 114
documents, 65 measures (57 documented, 8 tracked gaps), 7,731 chunks.

### Added

- `corpus_version` in every file's line-1 header, the manifest and the map; `bsc build
  --corpus-version <tag>` names a release build, otherwise the commit hash.
- Publication `status` (`osti_pdf`, `site_page`, `missing`) on every document, crosswalk
  row and chunk; declared per source in the registry, derived per document for measures.
- `source_url` and `publication_url` on every manifest row, in every file's header, in
  every overlay sidecar, and as `corpus_path` / `doc_url` on every crosswalk row.
- `index.json` and `sections.json` beside the map, validated against `schemas/`.
- A Published column in the map's tables; "Reading without a clone" in README and
  AGENTS.md; `AGENTS.md` as the canonical agent file with `CLAUDE.md` and `GEMINI.md`
  importing it; `llms.txt`; `LICENSE` (BSD-3), `CITATION.cff`, this file.

### Changed

- The two site-served measure PDFs moved from `upgrade_measures/draft_publications/files/`
  to `upgrade_measures/unpublished_docs/upgrade_measures/`, beside the six site-served
  measure pages: one class, status `site_page`.
- OSTI report 92504 is recorded under one canonical URL (`docs.nlr.gov`) in all four
  measure rows that share it, its header and its manifest row.
- `bsc validate` checks header fields against manifest rows, overlay links against
  artifacts, crosswalk locations against the manifest, and the index files' schema and
  freshness.

### Removed

- The four release-webinar slide decks (OSTI 85853, 87746, 89653, 92766) the upgrade-measures
  index page links outside the measures table: not measure documentation. 118 documents
  become 114. Their overlay sidecars remain in `overlays/`, unused.

### Deprecated

- `crosswalk.json` `doc_target` (the index page's literal link): use `doc_url` and
  `corpus_path`. Removed after this release.
