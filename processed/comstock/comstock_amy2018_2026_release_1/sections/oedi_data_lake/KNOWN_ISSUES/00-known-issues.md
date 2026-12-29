<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | KNOWN_ISSUES.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md?versionId=Q93Sw8m2cHe1KY9Swows3kVp36ccK3Ws | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/KNOWN_ISSUES.md | section: Known Issues | lines: 2-35 -->
# Known Issues

**Last updated: 2026-12-14**

Issues and limitations identified after publication, across all releases in this repository.

Statuses are dated. If your copy of this file is older than the dates below, re-fetch it — an issue recorded as open here may since have been resolved, and vice versa.

This file supersedes `2022/KNOWN_ISSUES.md`, which covered only the 2022 releases and was not reachable from anywhere else in the repository. That file remains in place so existing links keep working.

Each issue is also recorded in [`catalog.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.json) under `known_issues`, and referenced from the affected releases' entries via `known_issue_ids`, so automated consumers can check for issues without parsing this document.

| Issue | `catalog.json` id | Issue | `catalog.json` id |
|---|---|---|---|
| KI-001 | `split-aggregates-2025-resstock` | KI-018 | `resstock-2025-readme-amy2012-defined-as-2018` |
| KI-002 | `upgrade-lookup-incomplete-amy2012-2025` | KI-019 | `resstock-2025r1-electric-panel-capacity` |
| KI-003 | `missing-dictionaries` | KI-020 | `resstock-2025r1-column-applicability` |
| KI-004 | `dictionary-schema-variants` | KI-021 | `resstock-2024r2-electricity-energy-bills` |
| KI-005 | `upgrade-id-rendering-inconsistent` | KI-022 | `resstock-2024r2-measure-applicability` |
| KI-006 | `comstock-2025r3-california-swh` | KI-023 | `resstock-wall-type-maine` |
| KI-007 | `comstock-2025r2-package-naming` | KI-024 | `comstock-california-warehouse-hvac` |
| KI-008 | `dead-documentation-links` | KI-025 | `comstock-california-equipment-power-density` |
| KI-009 | `readme-directory-mismatch` | KI-026 | `comstock-california-ventilation-rates` |
| KI-010 | `unresolvable-upgrade-numbering-2024-1` | KI-027 | `comstock-2024r2-utility-bills-emissions` |
| KI-011 | `amy2012-missing-directories` | KI-028 | `comstock-2024r2-aggregate-discrepancy` |
| KI-012 | `small-sample-county-aggregates` | KI-029 | `comstock-2025r2-hawaii-amy2012-weather` |
| KI-013 | `comstock-field-name-missing-unit-suffix` | KI-030 | `comstock-2025r3-package-naming` |
| KI-014 | `comstock-dictionary-stale-2025r2` | KI-031 | `empty-occupancy-schedule-files-2021` |
| KI-015 | `comstock-undocumented-weight-applicability` | KI-032 | `resstock-2025-upgrade-names-mismatch` |
| KI-016 | `resstock-2025-columns-omitted-from-amy2018` | KI-033 | `resstock-2025-amy2018-upgrade-11-mislabelled` |
| KI-017 | `resstock-2025-enumeration-dictionary-not-utf8` | KI-100 | `kiva-foundation-2022` |

**13 of these affect published results**: KI-006, KI-007, KI-019, KI-021, KI-022, KI-023, KI-024, KI-025, KI-026, KI-027, KI-028, KI-029, KI-100.

