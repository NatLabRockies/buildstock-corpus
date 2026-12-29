<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | folder_structure.json | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/?list-type=2&delimiter=/&prefix=nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/ | publication_url: https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2F | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Folder structure and example file paths of 2026/comstock_amy2018_release_1 on the OEDI data lake

A map of this release's folder on the OEDI data lake, made by listing the public bucket on 2026-12-29 (108 list requests). Every path below was returned by the bucket on that day; none is inferred from a naming rule. Paths are relative to the release folder:

<https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/>

The URL of a file is that address followed by the file's path. A folder named `name=value` (`upgrade=0`, `state=AK`) is a partition: one folder per value. Only the first value of each partition was walked, in the bucket's key order, so `10` sorts before `2`; the count and the first values are given, and the other values' folders are laid out the same way. A count ending in `+` is a lower bound: the folder holds more than 5,000 entries, and counting stopped there.

## Files at the top level

- Files in the release folder: 8 (`.csv` 1, `.json` 2, `.md` 1, `.pdf` 1, `.tsv` 2, `.txt` 1).
- Files: `README.md` (39,385 bytes, 38.5 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md>
- `README.pdf` (298,802 bytes, 291.8 KB)
- `citation.txt` (1,924 bytes, 1.9 KB)
- `data_dictionary.tsv` (286,106 bytes, 279.4 KB)
- `enumeration_dictionary.tsv` (68,113 bytes, 66.5 KB)
- `manifest.json` (51,787 bytes, 50.6 KB)
- `measure_name_crosswalk.csv` (24,854 bytes, 24.3 KB)
- `upgrades_lookup.json` (4,151 bytes, 4.1 KB)

## building_energy_models/

- Path pattern: `building_energy_models/upgrade=<upgrade>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Files in `building_energy_models/upgrade=0/`: 5,000+ (all `.osm.gz`).
- First file: `building_energy_models/upgrade=0/bldg0000001-up0.osm.gz` (84,911 bytes, 82.9 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/building_energy_models/upgrade=0/bldg0000001-up0.osm.gz>

## comparison_plots/

- Files in `comparison_plots/`: 4 (`.html` 1, `.json` 1, `.md` 1, `.tsv` 1).
- Files: `comparison_plots/README.md` (17,382 bytes, 17.0 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/comparison_plots/README.md>
- `comparison_dashboard.html` (3,722,112 bytes, 3.5 MB)
- `data_dictionary.tsv` (29,561 bytes, 28.9 KB)
- `provenance.json` (5,275 bytes, 5.2 KB)

### comparison_plots/data/

- Files in `comparison_plots/data/`: 13 (all `.csv`).
- Files: `comparison_plots/data/ami_hourly_profiles.csv` (5,603,708 bytes, 5.3 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/comparison_plots/data/ami_hourly_profiles.csv>
- `ami_load_duration_curves.csv` (1,889,167 bytes, 1.8 MB)
- `ami_regions.csv` (2,297 bytes, 2.2 KB)
- `ami_sample_sizes.csv` (3,223 bytes, 3.1 KB)
- `ami_shape_by_region.csv` (11,393 bytes, 11.1 KB)
- `ami_shape_by_region_and_day_type.csv` (82,651 bytes, 80.7 KB)
- `annual_vs_cbecs.csv` (595,208 bytes, 581.3 KB)
- `annual_vs_cbecs_by_building_type_and_breakdown.csv` (479,819 bytes, 468.6 KB)
- `design_parameter_definitions.csv` (9,908 bytes, 9.7 KB)
- `design_parameters.csv` (3,898,917 bytes, 3.7 MB)
- `eui_distributions.csv` (979,029 bytes, 956.1 KB)
- `eui_histograms.csv` (1,012,640 bytes, 988.9 KB)
- `heating_fuel_shares.csv` (274,309 bytes, 267.9 KB)

## geographic_information/

- Files in `geographic_information/`: 8 (`.csv` 2, `.geojson` 6).
- Files: `geographic_information/map_of_pumas_in_census_region_1_northeast.geojson` (5,688,117 bytes, 5.4 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/geographic_information/map_of_pumas_in_census_region_1_northeast.geojson>
- `map_of_pumas_in_census_region_2_midwest.geojson` (5,524,834 bytes, 5.3 MB)
- `map_of_pumas_in_census_region_3_south.geojson` (21,994,693 bytes, 21.0 MB)
- `map_of_pumas_in_census_region_4_west.geojson` (19,023,377 bytes, 18.1 MB)
- `map_of_pumas_whole_us.geojson` (52,232,976 bytes, 49.8 MB)
- `map_of_us_states.geojson` (101,943 bytes, 99.6 KB)
- `spatial_tract_lookup_table_publish_v10.csv` (28,151,024 bytes, 26.8 MB)
- `stock_cluster_definition_2023.06.27.csv` (232,500 bytes, 227.1 KB)

## metadata_and_annual_results/

### metadata_and_annual_results/by_state_and_county/basic/csv/

- Path pattern: `metadata_and_annual_results/by_state_and_county/basic/csv/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results/by_state_and_county/basic/csv/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results/by_state_and_county/basic/csv/state=AK/county=G0200130/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results/by_state_and_county/basic/csv/state=AK/county=G0200130/AK_G0200130_upgrade0_basic.csv.gz` (7,988 bytes, 7.8 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results/by_state_and_county/basic/csv/state=AK/county=G0200130/AK_G0200130_upgrade0_basic.csv.gz>

### metadata_and_annual_results/by_state_and_county/basic/parquet/

- Path pattern: `metadata_and_annual_results/by_state_and_county/basic/parquet/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results/by_state_and_county/basic/parquet/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results/by_state_and_county/basic/parquet/state=AK/county=G0200130/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results/by_state_and_county/basic/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0_basic.parquet` (81,457 bytes, 79.5 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results/by_state_and_county/basic/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0_basic.parquet>

### metadata_and_annual_results/by_state_and_county/full/csv/

- Path pattern: `metadata_and_annual_results/by_state_and_county/full/csv/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results/by_state_and_county/full/csv/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results/by_state_and_county/full/csv/state=AK/county=G0200130/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results/by_state_and_county/full/csv/state=AK/county=G0200130/AK_G0200130_upgrade0.csv.gz` (58,482 bytes, 57.1 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results/by_state_and_county/full/csv/state=AK/county=G0200130/AK_G0200130_upgrade0.csv.gz>

### metadata_and_annual_results/by_state_and_county/full/parquet/

- Path pattern: `metadata_and_annual_results/by_state_and_county/full/parquet/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results/by_state_and_county/full/parquet/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results/by_state_and_county/full/parquet/state=AK/county=G0200130/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results/by_state_and_county/full/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0.parquet` (668,997 bytes, 653.3 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results/by_state_and_county/full/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0.parquet>

## metadata_and_annual_results_aggregates/

### metadata_and_annual_results_aggregates/by_state/basic/csv/

- Path pattern: `metadata_and_annual_results_aggregates/by_state/basic/csv/state=<state>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `metadata_and_annual_results_aggregates/by_state/basic/csv/state=AK/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/by_state/basic/csv/state=AK/AK_upgrade0_agg_basic.csv.gz` (295,191 bytes, 288.3 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state/basic/csv/state=AK/AK_upgrade0_agg_basic.csv.gz>

### metadata_and_annual_results_aggregates/by_state/basic/parquet/

- Path pattern: `metadata_and_annual_results_aggregates/by_state/basic/parquet/state=<state>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `metadata_and_annual_results_aggregates/by_state/basic/parquet/state=AK/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/by_state/basic/parquet/state=AK/AK_upgrade0_agg_basic.parquet` (356,196 bytes, 347.8 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state/basic/parquet/state=AK/AK_upgrade0_agg_basic.parquet>

### metadata_and_annual_results_aggregates/by_state/full/csv/

- Path pattern: `metadata_and_annual_results_aggregates/by_state/full/csv/state=<state>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `metadata_and_annual_results_aggregates/by_state/full/csv/state=AK/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/by_state/full/csv/state=AK/AK_upgrade0_agg.csv.gz` (2,561,474 bytes, 2.4 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state/full/csv/state=AK/AK_upgrade0_agg.csv.gz>

### metadata_and_annual_results_aggregates/by_state/full/parquet/

- Path pattern: `metadata_and_annual_results_aggregates/by_state/full/parquet/state=<state>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `metadata_and_annual_results_aggregates/by_state/full/parquet/state=AK/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/by_state/full/parquet/state=AK/AK_upgrade0_agg.parquet` (3,076,706 bytes, 2.9 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state/full/parquet/state=AK/AK_upgrade0_agg.parquet>

### metadata_and_annual_results_aggregates/by_state_and_county/basic/csv/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_county/basic/csv/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results_aggregates/by_state_and_county/basic/csv/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_county/basic/csv/state=AK/county=G0200130/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_county/basic/csv/state=AK/county=G0200130/AK_G0200130_upgrade0_agg_basic.csv.gz` (7,939 bytes, 7.8 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_county/basic/csv/state=AK/county=G0200130/AK_G0200130_upgrade0_agg_basic.csv.gz>

### metadata_and_annual_results_aggregates/by_state_and_county/basic/parquet/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_county/basic/parquet/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results_aggregates/by_state_and_county/basic/parquet/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_county/basic/parquet/state=AK/county=G0200130/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_county/basic/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0_agg_basic.parquet` (79,784 bytes, 77.9 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_county/basic/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0_agg_basic.parquet>

### metadata_and_annual_results_aggregates/by_state_and_county/full/csv/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_county/full/csv/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results_aggregates/by_state_and_county/full/csv/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_county/full/csv/state=AK/county=G0200130/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_county/full/csv/state=AK/county=G0200130/AK_G0200130_upgrade0_agg.csv.gz` (57,593 bytes, 56.2 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_county/full/csv/state=AK/county=G0200130/AK_G0200130_upgrade0_agg.csv.gz>

### metadata_and_annual_results_aggregates/by_state_and_county/full/parquet/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_county/full/parquet/state=<state>/county=<county>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `county=` in `metadata_and_annual_results_aggregates/by_state_and_county/full/parquet/state=AK/`: 28 values: `G0200130`, `G0200160`, `G0200200`, `G0200500`, …, `G0202900`. Walked: `county=G0200130`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_county/full/parquet/state=AK/county=G0200130/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_county/full/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0_agg.parquet` (653,197 bytes, 637.9 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_county/full/parquet/state=AK/county=G0200130/AK_G0200130_upgrade0_agg.parquet>

### metadata_and_annual_results_aggregates/by_state_and_puma/basic/csv/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_puma/basic/csv/state=<state>/puma=<puma>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `puma=` in `metadata_and_annual_results_aggregates/by_state_and_puma/basic/csv/state=AK/`: 5 values: `G02000101`, `G02000102`, `G02000200`, `G02000300`, `G02000400`. Walked: `puma=G02000101`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_puma/basic/csv/state=AK/puma=G02000101/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_puma/basic/csv/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg_basic.csv.gz` (236,756 bytes, 231.2 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_puma/basic/csv/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg_basic.csv.gz>

### metadata_and_annual_results_aggregates/by_state_and_puma/basic/parquet/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_puma/basic/parquet/state=<state>/puma=<puma>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `puma=` in `metadata_and_annual_results_aggregates/by_state_and_puma/basic/parquet/state=AK/`: 5 values: `G02000101`, `G02000102`, `G02000200`, `G02000300`, `G02000400`. Walked: `puma=G02000101`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_puma/basic/parquet/state=AK/puma=G02000101/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_puma/basic/parquet/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg_basic.parquet` (300,633 bytes, 293.6 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_puma/basic/parquet/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg_basic.parquet>

### metadata_and_annual_results_aggregates/by_state_and_puma/full/csv/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_puma/full/csv/state=<state>/puma=<puma>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `puma=` in `metadata_and_annual_results_aggregates/by_state_and_puma/full/csv/state=AK/`: 5 values: `G02000101`, `G02000102`, `G02000200`, `G02000300`, `G02000400`. Walked: `puma=G02000101`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_puma/full/csv/state=AK/puma=G02000101/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_puma/full/csv/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg.csv.gz` (1,896,449 bytes, 1.8 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_puma/full/csv/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg.csv.gz>

### metadata_and_annual_results_aggregates/by_state_and_puma/full/parquet/

- Path pattern: `metadata_and_annual_results_aggregates/by_state_and_puma/full/parquet/state=<state>/puma=<puma>/`
- Partition `state=`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Partition `puma=` in `metadata_and_annual_results_aggregates/by_state_and_puma/full/parquet/state=AK/`: 5 values: `G02000101`, `G02000102`, `G02000200`, `G02000300`, `G02000400`. Walked: `puma=G02000101`.
- Files in `metadata_and_annual_results_aggregates/by_state_and_puma/full/parquet/state=AK/puma=G02000101/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/by_state_and_puma/full/parquet/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg.parquet` (2,444,615 bytes, 2.3 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/by_state_and_puma/full/parquet/state=AK/puma=G02000101/AK_G02000101_upgrade0_agg.parquet>

### metadata_and_annual_results_aggregates/national/basic/csv/

- Files in `metadata_and_annual_results_aggregates/national/basic/csv/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/national/basic/csv/upgrade0_agg_basic.csv.gz` (49,064,595 bytes, 46.8 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/national/basic/csv/upgrade0_agg_basic.csv.gz>

### metadata_and_annual_results_aggregates/national/basic/parquet/

- Files in `metadata_and_annual_results_aggregates/national/basic/parquet/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/national/basic/parquet/upgrade0_agg_basic.parquet` (48,594,483 bytes, 46.3 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/national/basic/parquet/upgrade0_agg_basic.parquet>

### metadata_and_annual_results_aggregates/national/full/csv/

- Files in `metadata_and_annual_results_aggregates/national/full/csv/`: 70 (all `.csv.gz`).
- First file: `metadata_and_annual_results_aggregates/national/full/csv/upgrade0_agg.csv.gz` (514,704,966 bytes, 490.9 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/national/full/csv/upgrade0_agg.csv.gz>

### metadata_and_annual_results_aggregates/national/full/parquet/

- Files in `metadata_and_annual_results_aggregates/national/full/parquet/`: 70 (all `.parquet`).
- First file: `metadata_and_annual_results_aggregates/national/full/parquet/upgrade0_agg.parquet` (547,679,381 bytes, 522.3 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/metadata_and_annual_results_aggregates/national/full/parquet/upgrade0_agg.parquet>

## timeseries_aggregates/

### timeseries_aggregates/by_ashrae_iecc_climate_zone_2006/

- Path pattern: `timeseries_aggregates/by_ashrae_iecc_climate_zone_2006/upgrade=<upgrade>/ashrae_iecc_climate_zone_2006=<ashrae_iecc_climate_zone_2006>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `ashrae_iecc_climate_zone_2006=` in `timeseries_aggregates/by_ashrae_iecc_climate_zone_2006/upgrade=0/`: 17 values: `1A`, `2A`, `2B`, `3A`, …, `8`. Walked: `ashrae_iecc_climate_zone_2006=1A`.
- Files in `timeseries_aggregates/by_ashrae_iecc_climate_zone_2006/upgrade=0/ashrae_iecc_climate_zone_2006=1A/`: 15 (all `.csv`).
- Files: `timeseries_aggregates/by_ashrae_iecc_climate_zone_2006/upgrade=0/ashrae_iecc_climate_zone_2006=1A/up0-1a-fullservicerestaurant.csv` (12,296,425 bytes, 11.7 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_aggregates/by_ashrae_iecc_climate_zone_2006/upgrade=0/ashrae_iecc_climate_zone_2006=1A/up0-1a-fullservicerestaurant.csv>
- `up0-1a-grocery.csv` (10,784,246 bytes, 10.3 MB)
- `up0-1a-hospital.csv` (10,808,125 bytes, 10.3 MB)
- `up0-1a-largehotel.csv` (11,430,430 bytes, 10.9 MB)
- `up0-1a-largeoffice.csv` (10,709,843 bytes, 10.2 MB)
- `up0-1a-mediumoffice.csv` (10,720,140 bytes, 10.2 MB)
- `up0-1a-outpatient.csv` (11,058,514 bytes, 10.5 MB)
- `up0-1a-primaryschool.csv` (10,450,628 bytes, 10.0 MB)
- `up0-1a-quickservicerestaurant.csv` (10,025,708 bytes, 9.6 MB)
- `up0-1a-retailstandalone.csv` (10,018,383 bytes, 9.6 MB)
- `up0-1a-retailstripmall.csv` (9,431,654 bytes, 9.0 MB)
- `up0-1a-secondaryschool.csv` (10,869,531 bytes, 10.4 MB)
- `up0-1a-smallhotel.csv` (9,858,285 bytes, 9.4 MB)
- `up0-1a-smalloffice.csv` (10,110,946 bytes, 9.6 MB)
- `up0-1a-warehouse.csv` (8,441,840 bytes, 8.1 MB)

### timeseries_aggregates/by_building_america_climate_zone/

- Path pattern: `timeseries_aggregates/by_building_america_climate_zone/upgrade=<upgrade>/building_america_climate_zone=<building_america_climate_zone>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `building_america_climate_zone=` in `timeseries_aggregates/by_building_america_climate_zone/upgrade=0/`: 8 values: `Cold`, `Hot-Dry`, `Hot-Humid`, `Marine`, …, `Very Cold`. Walked: `building_america_climate_zone=Cold`.
- Files in `timeseries_aggregates/by_building_america_climate_zone/upgrade=0/building_america_climate_zone=Cold/`: 15 (all `.csv`).
- Files: `timeseries_aggregates/by_building_america_climate_zone/upgrade=0/building_america_climate_zone=Cold/up0-cold-fullservicerestaurant.csv` (12,641,655 bytes, 12.1 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_aggregates/by_building_america_climate_zone/upgrade=0/building_america_climate_zone=Cold/up0-cold-fullservicerestaurant.csv>
- `up0-cold-grocery.csv` (10,929,258 bytes, 10.4 MB)
- `up0-cold-hospital.csv` (11,676,499 bytes, 11.1 MB)
- `up0-cold-largehotel.csv` (11,776,643 bytes, 11.2 MB)
- `up0-cold-largeoffice.csv` (11,695,307 bytes, 11.2 MB)
- `up0-cold-mediumoffice.csv` (12,059,547 bytes, 11.5 MB)
- `up0-cold-outpatient.csv` (11,743,704 bytes, 11.2 MB)
- `up0-cold-primaryschool.csv` (11,864,174 bytes, 11.3 MB)
- `up0-cold-quickservicerestaurant.csv` (11,366,882 bytes, 10.8 MB)
- `up0-cold-retailstandalone.csv` (10,869,228 bytes, 10.4 MB)
- `up0-cold-retailstripmall.csv` (11,312,962 bytes, 10.8 MB)
- `up0-cold-secondaryschool.csv` (11,760,697 bytes, 11.2 MB)
- `up0-cold-smallhotel.csv` (10,665,038 bytes, 10.2 MB)
- `up0-cold-smalloffice.csv` (10,897,495 bytes, 10.4 MB)
- `up0-cold-warehouse.csv` (10,138,547 bytes, 9.7 MB)

### timeseries_aggregates/by_county/

- Path pattern: `timeseries_aggregates/by_county/upgrade=<upgrade>/county=<county>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `county=` in `timeseries_aggregates/by_county/upgrade=0/`: 3,135 values: `G0100010`, `G0100030`, `G0100050`, `G0100070`, …, `G5600450`. Walked: `county=G0100010`.
- Files in `timeseries_aggregates/by_county/upgrade=0/county=G0100010/`: 13 (all `.csv`).
- Files: `timeseries_aggregates/by_county/upgrade=0/county=G0100010/up0-g0100010-fullservicerestaurant.csv` (11,116,590 bytes, 10.6 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_aggregates/by_county/upgrade=0/county=G0100010/up0-g0100010-fullservicerestaurant.csv>
- `up0-g0100010-hospital.csv` (9,744,405 bytes, 9.3 MB)
- `up0-g0100010-largehotel.csv` (10,057,680 bytes, 9.6 MB)
- `up0-g0100010-mediumoffice.csv` (10,426,537 bytes, 9.9 MB)
- `up0-g0100010-outpatient.csv` (9,479,476 bytes, 9.0 MB)
- `up0-g0100010-primaryschool.csv` (10,214,147 bytes, 9.7 MB)
- `up0-g0100010-quickservicerestaurant.csv` (10,452,612 bytes, 10.0 MB)
- `up0-g0100010-retailstandalone.csv` (10,061,086 bytes, 9.6 MB)
- `up0-g0100010-retailstripmall.csv` (9,733,259 bytes, 9.3 MB)
- `up0-g0100010-secondaryschool.csv` (10,221,621 bytes, 9.7 MB)
- `up0-g0100010-smallhotel.csv` (10,033,207 bytes, 9.6 MB)
- `up0-g0100010-smalloffice.csv` (11,021,380 bytes, 10.5 MB)
- `up0-g0100010-warehouse.csv` (8,767,820 bytes, 8.4 MB)

### timeseries_aggregates/by_iso_rto_region/

- Path pattern: `timeseries_aggregates/by_iso_rto_region/upgrade=<upgrade>/iso_rto_region=<iso_rto_region>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `iso_rto_region=` in `timeseries_aggregates/by_iso_rto_region/upgrade=0/`: 8 values: `CAISO`, `ERCOT`, `MISO`, `NEISO`, …, `SPP`. Walked: `iso_rto_region=CAISO`.
- Files in `timeseries_aggregates/by_iso_rto_region/upgrade=0/iso_rto_region=CAISO/`: 15 (all `.csv`).
- Files: `timeseries_aggregates/by_iso_rto_region/upgrade=0/iso_rto_region=CAISO/up0-caiso-fullservicerestaurant.csv` (12,056,971 bytes, 11.5 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_aggregates/by_iso_rto_region/upgrade=0/iso_rto_region=CAISO/up0-caiso-fullservicerestaurant.csv>
- `up0-caiso-grocery.csv` (10,018,819 bytes, 9.6 MB)
- `up0-caiso-hospital.csv` (10,858,632 bytes, 10.4 MB)
- `up0-caiso-largehotel.csv` (11,336,005 bytes, 10.8 MB)
- `up0-caiso-largeoffice.csv` (10,596,545 bytes, 10.1 MB)
- `up0-caiso-mediumoffice.csv` (10,631,279 bytes, 10.1 MB)
- `up0-caiso-outpatient.csv` (10,721,303 bytes, 10.2 MB)
- `up0-caiso-primaryschool.csv` (10,504,476 bytes, 10.0 MB)
- `up0-caiso-quickservicerestaurant.csv` (10,031,709 bytes, 9.6 MB)
- `up0-caiso-retailstandalone.csv` (10,329,918 bytes, 9.9 MB)
- `up0-caiso-retailstripmall.csv` (9,476,554 bytes, 9.0 MB)
- `up0-caiso-secondaryschool.csv` (11,360,189 bytes, 10.8 MB)
- `up0-caiso-smallhotel.csv` (10,558,385 bytes, 10.1 MB)
- `up0-caiso-smalloffice.csv` (10,003,373 bytes, 9.5 MB)
- `up0-caiso-warehouse.csv` (9,296,762 bytes, 8.9 MB)

### timeseries_aggregates/by_puma/

- Path pattern: `timeseries_aggregates/by_puma/upgrade=<upgrade>/puma=<puma>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `puma=` in `timeseries_aggregates/by_puma/upgrade=0/`: 2,351 values: `G01000100`, `G01000200`, `G01000301`, `G01000302`, …, `G56000500`. Walked: `puma=G01000100`.
- Files in `timeseries_aggregates/by_puma/upgrade=0/puma=G01000100/`: 15 (all `.csv`).
- Files: `timeseries_aggregates/by_puma/upgrade=0/puma=G01000100/up0-g01000100-fullservicerestaurant.csv` (11,050,190 bytes, 10.5 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_aggregates/by_puma/upgrade=0/puma=G01000100/up0-g01000100-fullservicerestaurant.csv>
- `up0-g01000100-grocery.csv` (10,407,404 bytes, 9.9 MB)
- `up0-g01000100-hospital.csv` (11,007,245 bytes, 10.5 MB)
- `up0-g01000100-largehotel.csv` (11,353,861 bytes, 10.8 MB)
- `up0-g01000100-largeoffice.csv` (10,820,199 bytes, 10.3 MB)
- `up0-g01000100-mediumoffice.csv` (12,100,642 bytes, 11.5 MB)
- `up0-g01000100-outpatient.csv` (9,896,019 bytes, 9.4 MB)
- `up0-g01000100-primaryschool.csv` (10,347,759 bytes, 9.9 MB)
- `up0-g01000100-quickservicerestaurant.csv` (10,725,721 bytes, 10.2 MB)
- `up0-g01000100-retailstandalone.csv` (10,063,570 bytes, 9.6 MB)
- `up0-g01000100-retailstripmall.csv` (9,727,618 bytes, 9.3 MB)
- `up0-g01000100-secondaryschool.csv` (10,905,793 bytes, 10.4 MB)
- `up0-g01000100-smallhotel.csv` (10,539,560 bytes, 10.1 MB)
- `up0-g01000100-smalloffice.csv` (10,980,358 bytes, 10.5 MB)
- `up0-g01000100-warehouse.csv` (8,821,731 bytes, 8.4 MB)

### timeseries_aggregates/by_state/

- Path pattern: `timeseries_aggregates/by_state/upgrade=<upgrade>/state=<state>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `state=` in `timeseries_aggregates/by_state/upgrade=0/`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `timeseries_aggregates/by_state/upgrade=0/state=AK/`: 15 (all `.csv`).
- Files: `timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-fullservicerestaurant.csv` (12,017,578 bytes, 11.5 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_aggregates/by_state/upgrade=0/state=AK/up0-ak-fullservicerestaurant.csv>
- `up0-ak-grocery.csv` (9,567,742 bytes, 9.1 MB)
- `up0-ak-hospital.csv` (10,220,463 bytes, 9.7 MB)
- `up0-ak-largehotel.csv` (10,851,464 bytes, 10.3 MB)
- `up0-ak-largeoffice.csv` (10,796,449 bytes, 10.3 MB)
- `up0-ak-mediumoffice.csv` (9,524,584 bytes, 9.1 MB)
- `up0-ak-outpatient.csv` (9,736,368 bytes, 9.3 MB)
- `up0-ak-primaryschool.csv` (9,636,110 bytes, 9.2 MB)
- `up0-ak-quickservicerestaurant.csv` (9,820,795 bytes, 9.4 MB)
- `up0-ak-retailstandalone.csv` (9,899,681 bytes, 9.4 MB)
- `up0-ak-retailstripmall.csv` (9,575,476 bytes, 9.1 MB)
- `up0-ak-secondaryschool.csv` (11,187,331 bytes, 10.7 MB)
- `up0-ak-smallhotel.csv` (10,369,951 bytes, 9.9 MB)
- `up0-ak-smalloffice.csv` (9,760,390 bytes, 9.3 MB)
- `up0-ak-warehouse.csv` (8,895,057 bytes, 8.5 MB)

## timeseries_individual_buildings/

### timeseries_individual_buildings/by_state/

- Path pattern: `timeseries_individual_buildings/by_state/upgrade=<upgrade>/state=<state>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `state=` in `timeseries_individual_buildings/by_state/upgrade=0/`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `timeseries_individual_buildings/by_state/upgrade=0/state=AK/`: 950 (all `.parquet`).
- First file: `timeseries_individual_buildings/by_state/upgrade=0/state=AK/100057-0.parquet` (2,054,461 bytes, 2.0 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=0/state=AK/100057-0.parquet>

## weather/

- Files in `weather/`: 1 (all `.zip`).
- File: `weather/BuildStock_2018_FIPS_HI.zip` (1,107,769,462 bytes, 1.0 GB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/weather/BuildStock_2018_FIPS_HI.zip>

### weather/amy2018/

- Files in `weather/amy2018/`: 3,132 (all `.csv`).
- First file: `weather/amy2018/G0100010_2018.csv` (516,826 bytes, 504.7 KB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/weather/amy2018/G0100010_2018.csv>
