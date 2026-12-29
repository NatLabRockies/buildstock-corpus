<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md?versionId=oLSaufCSAqtxpODUUXBzboJ7t6b58Bs5 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/README.md | section: Changes to Upgrade IDs and Names | lines: 133-145 -->
## Changes to Upgrade IDs and Names

Upgrade IDs are assigned for each release. This release has 70 upgrade IDs, 0 (the baseline) through 69. Of the 65 upgrades carried over from 2025 Release 3, 61 have a different upgrade ID in this release; for example, Wall Insulation was upgrade 48 and is upgrade 52. To compare an upgrade across releases, use its Measure ID in measure_name_crosswalk.csv, not its upgrade ID.

Two upgrades carried over from 2025 Release 3 have a different name in this release:

| Measure ID | Name in 2025 Release 3 | Name in 2026 Release 1 |
|---|---|---|
| hvac_0020 | Standard Performance HP RTU, Electric Backup, 32F Minimum Compressor Lockout | Standard Performance HP RTU, Electric Backup, 32F Lockout |
| hvac_0021 | Commercial HVAC Challenge HP RTU, Electric Backup | Commercial HVAC Challenge HP RTU, Electric Backup, -10F Lockout |

Three more upgrades carry corrected names in this release. In 2025 Release 3 the names of Package 3 (pkg_0003) and Package 4 (pkg_0004) were swapped (KI-030 in [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md)), and Code Envelope (env_0006) appears as `Code_Envelop` in the `in.upgrade_name` column. In this release each of the three is published under the name that matches its contents. Use the Measure ID in measure_name_crosswalk.csv to match these upgrades across releases.

