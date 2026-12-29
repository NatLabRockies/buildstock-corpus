<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Changelog | lines: 299-356 -->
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
