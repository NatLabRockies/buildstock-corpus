<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | KNOWN_ISSUES.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md?versionId=Q93Sw8m2cHe1KY9Swows3kVp36ccK3Ws | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/KNOWN_ISSUES.md | section: Status | lines: 36-81 -->
## Status

Each entry states where it stands as of the **Last updated** date above, rather than describing the repository as it once was. Several issues were resolved by the same change that published this file, so they are dated to it.

The same values are in `catalog.json` as `known_issues[].status` and `known_issues[].status_date`, so an automated consumer can filter without parsing this document.

| Issue | Status | Issue | Status |
|---|---|---|---|
| KI-001 | Fix in progress | KI-018 | **Resolved 2026-08-05** |
| KI-002 | **Resolved 2026-12-14** | KI-019 | Open |
| KI-003 | Partially resolved | KI-020 | Open |
| KI-004 | Partially resolved | KI-021 | Open |
| KI-005 | Will not be changed | KI-022 | Open |
| KI-006 | Open | KI-023 | Open |
| KI-007 | Open | KI-024 | Open |
| KI-008 | **Resolved 2026-08-05** | KI-025 | Open |
| KI-009 | Partially resolved | KI-026 | Will not be changed |
| KI-010 | Open | KI-027 | Open |
| KI-011 | Open | KI-028 | Open |
| KI-012 | Inherent | KI-029 | Will not be changed |
| KI-013 | **Resolved 2026-08-05** | KI-030 | Will not be changed |
| KI-014 | Open | KI-031 | Will not be changed |
| KI-015 | Open | KI-032 | **Resolved 2026-12-14** |
| KI-016 | Will not be changed | KI-033 | Will not be changed |
| KI-017 | **Resolved 2026-08-05** | KI-100 | Will not be changed |

| Status | Meaning |
|---|---|
| **Open** | Still true as of the date above |
| **Fix in progress** | Scheduled work that has not yet landed |
| **Resolved `<date>`** | The fix has landed as of that date. Recorded rather than deleted, so anyone holding an earlier copy of the data or documentation knows what changed |
| **Partially resolved** | Corrected in the new file; the original artifact still carries the defect |
| **Will not be changed** | Permanent, by decision. The workaround is the answer |
| **Inherent** | A property of the data, not a defect to repair |

**Severity**

| Level | Meaning |
|---|---|
| **Critical** | Will silently produce wrong or missing results for a common access pattern |
| **Significant** | Affects correctness of results or blocks a documented use |
| **Caution** | Requires a workaround; failure is visible |
| **Informational** | Worth knowing; no action required |

---

