<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# End Use Load Profiles for the U.S. Building Stock

This collection of datasets describes the energy consumption of the U.S. residential and commercial building stock, broken down by building type (single-family home, office, restaurant, etc.) and end use (heating, cooling, lighting, etc.) at a 15-minute time interval. For details on how the datasets were created and validated, see the [project website](https://www.nlr.gov/buildings/end-use-load-profiles).

Published by the National Laboratory of the Rockies (NLR). Datasets released before December 2025 were published under the laboratory's former name, the National Renewable Energy Laboratory (NREL), and their citations reflect that.

- **Bucket:** `oedi-data-lake`, region `us-west-2`, public read
- **Root prefix:** `nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/`
- **DOI:** [10.25984/1876417](https://doi.org/10.25984/1876417) · **License:** CC BY 4.0
- **Catalog:** [data.openei.org/submissions/4520](https://data.openei.org/submissions/4520)

## Start here

| If you are | Read |
|---|---|
| A person exploring the data | This file, then the README inside the release you choose |
| Writing code or an automated agent | [`catalog.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.json) → the release's `manifest.json` → [`AGENT_GUIDE.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md) |
| Checking whether a release has problems | [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md) |

`catalog.json` is machine-generated from the bucket and lists every release with its status, upgrades, dictionaries, and known issues. Prefer it to listing the bucket: some directories hold over 300,000 objects.

### Files at this level

| File | What it is |
|---|---|
| [`catalog.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.json) | Every release: status, successor, upgrades, dictionaries, known issues, manifest pointer |
| [`catalog.schema.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.schema.json) | JSON Schema for `catalog.json` (Draft 2020-12) |
| [`manifest.schema.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/manifest.schema.json) | JSON Schema for each release's `manifest.json` |
| [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md) | Every known defect, across all releases, with severity and workarounds |
| [`AGENT_GUIDE.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md) | Key construction, release selection and unit semantics, written for automated consumers |

Both JSON files carry a `$schema` pointer to the schema above, so a validator resolves it without configuration:

```bash
check-jsonschema --schemafile catalog.schema.json catalog.json
```

## Choosing a release

Releases live at `<publication_year>/<release_name>/`. **The year in the path is the publication year, not the weather year** — `2025/comstock_amy2012_release_2` is a 2025 publication driven by 2012 weather.

```
<dataset_type>_<weather>_release_<n>
   resstock        amy2018     release_1
```

- **dataset_type** — `resstock` (residential) or `comstock` (commercial)
- **weather** — `amy<year>` actual meteorological year, or `tmy3` typical meteorological year 1991–2005
- **release_\<n\>** — sequence within the publication year. A `release_<n>.<m>` form (used in 2022) is a revision of `release_<n>`.

Releases form **lineages** by dataset type and weather. Each lineage advances independently, so the newest release in one lineage may be years older than another. Pick by lineage, not by the newest year folder.

**The 2025 releases define the intended naming and layout convention.** Releases published before 2025 differ in directory names, partition padding, and file naming. Those differences are historical and are documented rather than corrected — see the per-release entries in `catalog.json` and "Earlier layouts" below.

| Lineage | Current release | Note |
|---|---|---|
| resstock / amy2018 | `2025/resstock_amy2018_release_1` | |
| resstock / amy2012 | `2025/resstock_amy2012_release_1` | No data dictionary; upgrade lookup incomplete |
| resstock / tmy3 | `2024/resstock_tmy3_release_2` | No 2025 release |
| comstock / amy2018 | `2025/comstock_amy2018_release_3` | |
| comstock / amy2012 | `2025/comstock_amy2012_release_2` | |
| comstock / tmy3 | `2021/comstock_tmy3_release_1` | Not updated since 2021 |

**AMY** files contain measured weather from a specific year and are appropriate where weather events must be realistically synchronised across locations. **TMY3** files contain typical weather and are appropriate where an average load profile is wanted; TMY3 weather is **not** synchronised between locations — one location may be in a heat wave while a neighbour is mild.

### Prefixes that are not releases

`2021/EULP TAG Meeting Presenations/` holds Technical Advisory Group presentations, not data. Automated consumers should filter to entries where `kind == "data_release"` in `catalog.json`.

### One anomalous release

Everything described in this README applies to the 22 releases that follow the standard conventions. **`2024/resstock_dataset_2024.1/` does not, and is the sole exception.**

**It contains no timeseries data of any kind** — no `timeseries_aggregates/`, no `timeseries_individual_buildings/`, and no `building_energy_models/`. It is an annual-results-only release: 5.9 TB across 30,055 objects, covering 260 upgrade packages, comprising metadata, annual results by state and national, weather, and geographic information.

It also differs in three other ways:

- Its contents are nested one level deeper than every other release, under `resstock_tmy3/`.
- It has no `upgrades_lookup.json`. Upgrades are described in `Measure Package Index.csv` by decimal package number (`1.01`–`15.28`), while the data files use sequential integers (`upgrade1.parquet`–`upgrade260.parquet`). A crosswalk between the two is not currently published, so the upgrade numbering cannot be resolved.
- An `UnderConstruction.txt` at its root states that available data is ready to use and that building models were expected "by May 3rd"; no year is given and the prefix has not changed since 2024.

Its data dictionary and enumeration dictionary are present and valid, so column-level interpretation is sound.

This release is marked `kind: "anomalous_release"` in `catalog.json`, with its full deviation list under `repository.anomaly_notes`. Treat it as a special case; the conventions documented elsewhere in this README are not written to accommodate it.

## Directory structure

Structure has changed across releases. The layouts below describe the **current** releases; earlier releases differ, and each release's own `manifest.json` is authoritative for that release.

### ResStock — current layout

```
<year>/resstock_<weather>_release_<n>/
├── README.md                                   # release documentation (canonical)
├── manifest.json                               # machine-readable inventory and key templates
├── data_dictionary.tsv                         # column names, types, units, enumerations
├── enumeration_dictionary.tsv                  # permitted values per characteristic
├── upgrades_lookup.json                        # upgrade_id -> upgrade name
├── citation.txt                                # citation for this release
├── building_energy_models/
│   └── upgrade=<id>/                           # unpadded id
│       └── bldg<building_id:07d>-up<id:02d>.zip
├── metadata_and_annual_results/                # characteristics + annual results
│   ├── by_state/full/{csv,parquet}/state=<ST>/<ST>_upgrade<id>.csv.gz
│   └── national/full/{csv,parquet}/upgrade<id>.parquet
├── timeseries_aggregates/                      # 15-min profiles summed over a geography
│   └── by_{state,ashrae_iecc_climate_zone_2004,building_america_climate_zone,iso_rto_region}/
│       └── upgrade=<id>/<geography>=<value>/up<id:02d>-<geo>-<building_type>.csv
├── timeseries_individual_buildings/
│   └── by_state/upgrade=<id>/state=<ST>/<building_id>-<id>.parquet
├── weather/state=<ST>/<county_gisjoin>_<year>.csv
└── geographic_information/                     # geojson boundaries + tract lookup
```

> **Known defect, fix in progress.** In `2025/resstock_amy2018_release_1` and `2025/resstock_amy2012_release_1`, aggregates for upgrades 29–32 were published to a temporary location, `timeseries_aggregates_new_env/`, instead of `timeseries_aggregates/`. They are being regenerated into the correct location. Requesting upgrades 29–32 from `timeseries_aggregates/` currently returns no data and no error. See [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md) for the interim path — do not build against it, as it will be removed once regeneration completes.

`comparisons/`, where present, holds a presentation dashboard rather than analysis data.

### ComStock — current layout

```
<year>/comstock_<weather>_release_<n>/
├── README.pdf                                  # release documentation
├── manifest.json
├── data_dictionary.tsv
├── enumeration_dictionary.tsv
├── upgrades_lookup.json
├── measure_name_crosswalk.csv                  # maps measures across releases
├── building_energy_models/
│   └── upgrade=<id:02d>/                       # ZERO-PADDED, unlike the trees below
│       └── bldg<building_id:07d>-up<id:02d>.osm.gz
├── metadata_and_annual_results/
│   └── by_state_and_county/{basic,full}/{csv,parquet}/
│       └── state=<ST>/county=<gisjoin>/<ST>_<gisjoin>_upgrade<id>[_basic].parquet
├── metadata_and_annual_results_aggregates/
│   └── {national,by_state,by_state_and_county,by_state_and_puma}/{basic,full}/{csv,parquet}/
│       └── upgrade<id>_agg.parquet
├── timeseries_aggregates/
│   └── by_{state,county,puma,ashrae_iecc_climate_zone_2006,building_america_climate_zone,iso_rto_region}/
│       └── upgrade=<id>/<geography>=<value>/up<id>-<geo>-<building_type>.csv
├── timeseries_individual_buildings/
│   └── by_state/upgrade=<id>/state=<ST>/<building_id>-<id>.parquet
├── weather/<weather>/<county_gisjoin>_<year>.csv
├── geographic_information/
├── comparison_plots/                           # QA plots, not analysis inputs
└── commercial_gap_model/
```

### Differences that break shared code

| | ResStock | ComStock |
|---|---|---|
| Aggregate filename prefix | `up00-`, `up09-`, `up10-` | `up0-`, `up9-`, `up10-` |
| Model partition directory | `upgrade=0` | `upgrade=00` |
| Annual results partitioning | `by_state` | `by_state_and_county`, with `state=`/`county=` levels |
| Detail levels | `full` only | `basic` and `full` |
| Weather layout | `weather/state=<ST>/` | `weather/<weather>/` (flat) |
| ASHRAE climate zone vintage | `..._2004` | `..._2006` |
| Tract lookup filename | `spatial_tract_lookup_table.csv` | `spatial_tract_lookup_table_publish_v10.csv` |

The aggregate filename prefixes **agree for two-digit upgrade IDs and disagree for single-digit ones**, so code tested on upgrade 10 can still fail on the baseline.

### Convention for releases published from 2026

**Unpadded everywhere.** `up0-`, not `up00-`. `upgrade=0`, not `upgrade=00`.

This is unambiguous, it matches the integer IDs in `upgrades_lookup.json`, and it is
already what most partition directories use. It applies to **new releases only**:
nothing published before 2026 is being renamed, because that would move hundreds of
thousands of keys and break code that works today.

The manifests make this checkable rather than aspirational. Every directory records
`filename_rendering.upgrade` and, for each partition key, a `rendering` of either
`unpadded` or `zero-padded-2`. A release published from 2026 onward that emits a
padded form in either place fails the publication checks, so new variants cannot be
added silently — which is how the current four arose.

Existing releases keep their renderings and keep describing them. A consumer should
read `filename_rendering` and `partition_keys[].rendering` from the manifest rather
than assuming either form.

### Earlier layouts

Pre-2025 releases differ from the convention above. These differences are documented here for interpretation; the files are not being renamed.

- **2021** releases use a flat `metadata/metadata.parquet`, a `timeseries_aggregates_metadata/` directory, no upgrade partitioning (baseline only), and `upgrade_dictionary.tsv` rather than `upgrades_lookup.json`. ResStock 2021 also has `occupancy_schedules/` and `correction_factors/`.
- **2022** ResStock releases introduce `upgrade=<id>` partitioning, `metadata/baseline.parquet` plus `metadata/upgrade<NN>.parquet`, and `metadata_and_annual_results/`. The `.1` revisions add `metadata_income/` and `buildstock.csv`.
- **2023–2024** releases move toward the current layout. `2023/comstock_amy2018_release_1` calls its model directory `building_energy_model_files/`; 2024 ResStock nests models under `model_and_schedule_files/building_energy_models/`.

## What each directory contains

**metadata_and_annual_results** — Building characteristics (vintage, floor area, HVAC type, etc.) and annual energy consumption by end use and fuel, one row per building per upgrade. Described by `data_dictionary.tsv` and `enumeration_dictionary.tsv`.

**timeseries_aggregates** — Summed energy consumption for all buildings of a given type in a geography, at 15-minute resolution. Each file includes `models_used` (number of models in the aggregate) and `units_represented` (residential, dwelling units) or `floor_area_represented` (commercial, ft²).

> **Warning.** In sparsely populated counties the number of models behind an aggregate may be in single digits, making the profile unrealistic. Check `models_used` before use. To limit uncertainty to roughly 15%, at least 1,000 individual dwelling models are recommended for a conclusion.

**timeseries_individual_buildings** — Raw per-building 15-minute timeseries. This is a very large number of files. Filenames correspond to the `bldg_id` column in the annual-results files.

**building_energy_models** — The models that were run, in [OpenStudio](https://www.openstudio.net/) format for ComStock and older ResStock, and HPXML for recent ResStock. These use the [EnergyPlus](https://energyplus.net/) simulation engine.

**weather** — Key weather parameters used to drive the simulations, in CSV rather than EnergyPlus EPW format for easier analysis. **Weather timestamps are local standard time**, a different basis from the results files.

**geographic_information** — GeoJSON boundaries for states and PUMAs, and a lookup table mapping census tracts to other geographies.

## Upgrades

Every release ships `upgrades_lookup.json` mapping upgrade IDs to names; upgrade `0` is always the baseline existing stock. Upgrade counts range from 1 in the 2021 releases to 66 in `2025/comstock_amy2018_release_3`.

**Upgrade IDs are not stable across releases.** Upgrade 5 in one release is not upgrade 5 in another. Use `measure_name_crosswalk.csv`, where present, to follow a measure across releases.

Some releases have gaps in their ID sequence, and in at least one case the lookup is incomplete relative to the data on disk — see [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md).

## File formats

| Format | Contents | How to read |
|---|---|---|
| `.parquet` | Annual results, individual timeseries | `pandas`, `pyarrow`, Spark |
| `.csv`, `.csv.gz` | Aggregates, weather, annual results | `pandas`, spreadsheet software |
| `.tsv` | Dictionaries. TSV is used so descriptions may contain commas | `pandas` with `sep='\t'` |
| `.json` | Upgrade lookups, catalog, manifests | any JSON reader |
| `.geojson` | Geographic boundaries | `geopandas`, any GIS tool |
| `.osm.gz`, `.zip` | Building energy models | OpenStudio SDK / application |

Some Parquet files in `timeseries_aggregates_new_env/` are split as `<name>_chunk_<i>_of_<n>.parquet` and must be concatenated; reading one chunk yields partial data.

## Dictionary files

**`data_dictionary.tsv`** describes the columns in the metadata and timeseries files. Baseline characteristics start with `in.`, simulation outputs with `out.`, and post-measure characteristics with `upgrade.`. Enumerations are separated by `|`.

**`enumeration_dictionary.tsv`** expands the permitted values for each characteristic.

### One schema for every release

Historically these files had seven different header layouts. ComStock ordered `field_name` before `field_location`, ResStock did the reverse, the enumerations column carried four different names, and in the newest ResStock release it was missing entirely — so no single parser could read them all.

**Every release now has a dictionary on one standardized schema**, with fixed columns in a fixed order:

`field_name` · `field_location` · `data_type` · `units` · `field_description` · `allowable_enumerations`

ComStock adds `in_full_metadata_file` and `in_basic_metadata_file`. `enumeration_dictionary.tsv` is always `metadata_column` · `enumeration` · `enumeration_description`.

Where the standardized file lives depends on the release generation:

| Releases | Standardized file | Original |
|---|---|---|
| 2025 | `data_dictionary.tsv`, `enumeration_dictionary.tsv` | Replaced in place |
| 2021–2024 | `data_dictionary_standardized.tsv`, `enumeration_dictionary_standardized.tsv` | **Unchanged**, still published beside it |

Every standardized file opens with a provenance comment naming what it was derived from. Readers configured with `comment='#'` skip it:

```
# standardized_schema_version=1.0.0 generated=2026-08-05 source=dd-v4
```

`catalog.json` records the original schema variant for every release, so historical files stay interpretable. **Parse by header name, never by column position** — the originals in Tier B still carry their historical layouts.

### Caveats worth knowing

- **Two releases ship no dictionary of their own.** `2025/comstock_amy2018_release_1` and `2025/resstock_amy2012_release_1` carry a copy from their nearest sibling, marked `status=provisional` in the provenance line. Treat a provisional dictionary as approximate until it is verified.
- **`2025/comstock_amy2018_release_2` and `2025/comstock_amy2012_release_2` have a dictionary that lags their data**, carrying the previous generation's column names. Resolve those columns from `2025/comstock_amy2018_release_3`'s dictionary instead. See KI-014.
- **`weight` and the `applicability.*` columns are undocumented** in the 2025 ComStock releases. `weight` is the number of real buildings a model represents and is required for any stock-level total. See KI-015.

Full detail in [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md).

## Model limitations

Distinct from [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md), which records things that are *wrong*. These are things the models deliberately do not represent. They apply to every release and are **not** reproduced here — the linked pages are authoritative and are maintained alongside the models.

**ComStock**

- [Building types not included](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/building_types_not_included.html) — the commercial stock is not covered exhaustively
- [Gas consumption is underrepresented](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/gas_consumption_underrepresented.html)
- [Sample size considerations](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/sample_size_considerations.html)
- [Hospital modeling](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/hospital_modeling.html)

**ResStock**

- [Building types not represented](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Building_Types.html)
- [One row of data is not one real house](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/One_Row_Data_House.html)
- [Why individual measures should not be combined](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Individual_Measures_Not_Combined.html)
- [How many samples are required](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Number_of_samples.html)

Full listings: [ResStock resources](https://natlabrockies.github.io/ResStock.github.io/docs/resources/resources.html) · [ComStock resources](https://natlabrockies.github.io/ComStock.github.io/docs/resources/resources.html)

## Units and timestamps

- Energy consumption is in **kWh** unless the release's `data_dictionary.tsv` says otherwise.
- Results timestamps are **15-minute period-ending in EST**: `2018-01-01 00:30:00` covers 00:15:00–00:30:00 EST.
- Weather timestamps are **local standard time**. Convert before joining weather to results.

## Citation

**Every release has a `citation.txt`.** It identifies that specific release — name, publication year, publisher, S3 location and license — and gives a suggested citation. Where a release predates December 2025 it names NREL; later releases name NLR.

The DOI, [10.25984/1876417](https://doi.org/10.25984/1876417), identifies the **repository**, not an individual release. Cite the release path alongside it so the specific release you used is identifiable — two releases in the same lineage can differ materially, and the DOI alone will not distinguish them.

## Changelog

### 2026-08-05
- Added a `README.md` to **every** release. Releases with no authored documentation carry a generated one recording status, successor, contents and known issues.
- Added `citation.txt` to every release. Previously four of twenty-three had one, despite the root README directing users to it.
- Normalized every `data_dictionary.tsv` and `enumeration_dictionary.tsv` onto one standardized schema. 2025 releases are standardized in place; earlier releases keep their originals unchanged and gain a `*_standardized.tsv` sidecar.
- Corrected 4,679 `field_name` values in the ComStock dictionaries, which omitted the `..unit` suffix their own data columns carry and so did not join to that data.
- Checked every dictionary against the release's actual Parquet schema, in both directions. Six releases match exactly; the remaining gaps are recorded in `KNOWN_ISSUES.md`.
- Added `manifest.json` to every current release, not just one.
- Published `catalog.schema.json` and `manifest.schema.json` at this level. `catalog.json` and each `manifest.json` now carry a `$schema` pointer, so validation needs no configuration.
- Repaired five documentation links that returned HTTP 404 after the organization rename, in the current ComStock and ResStock READMEs.
- Recorded seven further known issues, including two that affect published results and were previously documented only outside this repository.

### 2026-08-04
- Root README rewritten against the current bucket contents. The previous version described the 2021–2022 layout only and had not been updated for the twelve releases published since.
- Added `catalog.json` and per-release `manifest.json` for machine-readable discovery.
- Added repository-level `KNOWN_ISSUES.md` covering all releases, replacing the release-year-scoped file at `2022/KNOWN_ISSUES.md`.
- Added `AGENT_GUIDE.md` for automated consumers.
- Established the 2025 releases as the naming and layout baseline; earlier differences are documented rather than corrected.
- Recorded that aggregates for upgrades 29–32 in two 2025 ResStock releases are in a temporary location pending regeneration.
- Documented the ResStock/ComStock differences in upgrade padding, partitioning, and weather layout.
- Noted `2024/resstock_dataset_2024.1` as an anomalous, annual-results-only release.
- Corrected a dead documentation link, a corrupted block in the directory tree, and several typographical errors.
- Publisher name updated to NLR at repository level; release-level citations retain the name current at their publication date.

### 2022-11-23
- README updates; completion of EUSS directory structure.

### 2022-11-16
- Completed upload of 2022.1 release — first round of residential savings shapes.
- Technical documentation for 2022.1 edited.

### 2022-06-07
- Corrected energy use intensity results in the residential AMY2018 and TMY3 individual building timeseries files. Previous results did not have unit conversions correctly applied.

### 2022-06-02
- Corrected demand results in the residential AMY2018 and TMY3 `metadata.parquet` and `metadata.tsv` files. Previous results were a factor of four too high.

### 2022-03-07
- **MAJOR** Corrected all commercial aggregates in the AMY2018 and TMY3 datasets, fixing an issue where some end uses were blank and the end-use totals therefore did not match the fuel totals.
- **MAJOR** Corrected units in `data_dictionary.tsv` for the commercial AMY2018 and TMY3 datasets; all energy consumption is in kWh.
- Corrected total site energy consumption in `metadata.parquet` and `metadata.tsv` from million Btu to kWh.
- Added QOI report columns and other metadata to the commercial metadata files.

### 2022-02-02
- Added floor, wall, duct, and door area calculations to the residential metadata and data dictionary files.

### 2022-01-20
- Added residential occupancy schedule files for all building models in the 2018 AMY and TMY3 datasets.
- Added ComStock OpenStudio models for the 2018 AMY and TMY3 datasets.
- Added state-level timeseries aggregations by building type for the commercial and residential AMY2018 and TMY3 datasets.
- Reorganised `by_puma` and `by_county` timeseries aggregations into state folders.
- Renamed `<geography>-multi-family_with_5+_units.csv` to `<geography>-multi-family_with_5plus_units.csv` so files download when clicked.
- Renamed Hawaii's AMY weather files for consistency.
- Added QOI fields to the residential and commercial metadata and data dictionary files.

### 2021-10-21
- Initial publication of dataset.
