<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | folder_structure.json | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/?list-type=2&delimiter=/&prefix=nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/ | publication_url: https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2F | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/folder_structure.md | section: timeseries_individual_buildings/ | lines: 346-355 -->
## timeseries_individual_buildings/

### timeseries_individual_buildings/by_state/

- Path pattern: `timeseries_individual_buildings/by_state/upgrade=<upgrade>/state=<state>/`
- Partition `upgrade=`: 70 values: `0`, `1`, `10`, `11`, …, `9`. Walked: `upgrade=0`.
- Partition `state=` in `timeseries_individual_buildings/by_state/upgrade=0/`: 51 values: `AK`, `AL`, `AR`, `AZ`, …, `WY`. Walked: `state=AK`.
- Files in `timeseries_individual_buildings/by_state/upgrade=0/state=AK/`: 950 (all `.parquet`).
- First file: `timeseries_individual_buildings/by_state/upgrade=0/state=AK/100057-0.parquet` (2,054,461 bytes, 2.0 MB), at <https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=0/state=AK/100057-0.parquet>

