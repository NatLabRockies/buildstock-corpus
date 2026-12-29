<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Upgrades | lines: 207-214 -->
## Upgrades

Every release ships `upgrades_lookup.json` mapping upgrade IDs to names; upgrade `0` is always the baseline existing stock. Upgrade counts range from 1 in the 2021 releases to 66 in `2025/comstock_amy2018_release_3`.

**Upgrade IDs are not stable across releases.** Upgrade 5 in one release is not upgrade 5 in another. Use `measure_name_crosswalk.csv`, where present, to follow a measure across releases.

Some releases have gaps in their ID sequence, and in at least one case the lookup is incomplete relative to the data on disk — see [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md).

