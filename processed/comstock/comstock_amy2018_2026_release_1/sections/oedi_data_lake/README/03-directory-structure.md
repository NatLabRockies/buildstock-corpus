<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Directory structure | lines: 87-190 -->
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

