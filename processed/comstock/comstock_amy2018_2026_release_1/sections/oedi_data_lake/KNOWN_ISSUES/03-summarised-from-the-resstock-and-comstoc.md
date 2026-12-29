<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | KNOWN_ISSUES.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md?versionId=Q93Sw8m2cHe1KY9Swows3kVp36ccK3Ws | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/KNOWN_ISSUES.md | section: Summarised from the ResStock and ComStock known-issue pages | lines: 447-601 -->
## Summarised from the ResStock and ComStock known-issue pages

These are **summaries**. The authoritative text, with magnitudes, per-state
breakdowns and worked workarounds, is on the linked page — follow it before
acting on any of them. They are reproduced here because a consumer working from
S3 has no path to those pages, and several affect published results.

Two upstream issues are written out in full earlier in this file, because they affect a current release and were found during the review: KI-006, KI-007.

Upstream listings: [ResStock](https://natlabrockies.github.io/ResStock.github.io/docs/resources/resources.html#resstock-limitations-and-known-issues) · [ComStock](https://natlabrockies.github.io/ComStock.github.io/docs/resources/resources.html#known-issues)

### KI-019 · ResStock 2025 Release 1 Electric Panel Capacity
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** `2025/resstock_amy2018_release_1`, `2025/resstock_amy2012_release_1`

Electric panel capacity outputs are WRONG where an HVAC measure is a like-for-like replacement: the NEC load calculation counts the replacement as a new load, so panel constraints are overstated. Seven capacity columns are affected, across measures covering most of the stock. Do not use those columns for these measures.

[Full detail upstream](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Issue_2025_1_Electric_Panel_Capacity.html)

---

### KI-020 · ResStock 2025 Release 1 Column Applicability
**Severity:** Caution · **Identified:** 2026-08-05 · **Affects results:** No
**Status: Open**

**Affected:** `2025/resstock_amy2018_release_1`, `2025/resstock_amy2012_release_1`

Three upgrade.* columns are populated for only some of the upgrades they should cover: upgrade.heating_fuel, upgrade.hvac_heating_type_and_fuel and upgrade.hvac_detailed_performance_data. The values present are correct; values are missing rather than wrong, and can be inferred from other columns.

[Full detail upstream](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Issue_2025_1_Column_Applicability.html)

---

### KI-021 · ResStock 2024 Release 2 Electricity and Energy Bills
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** `2024/resstock_amy2018_release_2`, `2024/resstock_tmy3_release_2`

Electricity and energy bills were computed from three different rate sets, so bills are internally inconsistent and bill SAVINGS can be nonsensical -- a bill can rise while consumption falls. Savings are affected more than absolute bills. Gas, propane and oil bills are unaffected. Upstream gives a recalculation procedure.

[Full detail upstream](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Issue_2024_2_Electricity_and_Energy_Bills.html)

---

### KI-022 · ResStock 2024 Release 2 Measure Applicability
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** `2024/resstock_amy2018_release_2`, `2024/resstock_tmy3_release_2`

Dual-fuel heat pump measures (upgrades 4, 9 and 14) are marked not-applicable for a subset of models that should have received them, so their upgrade results equal the baseline. Roughly 2% of models nationally, varying widely by state.

[Full detail upstream](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Issue_2024_2_Measure_Applicability.html)

---

### KI-023 · Wall Type Issue, Especially in Maine
**Severity:** Caution · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** 13 releases — see `known_issue_ids` in `catalog.json`

Maine wall types are mis-characterised in the source assessor data, showing far more masonry and far less wood framing than local experts expect. Affects wall type, wall exterior finish, and the applicability of measures that require wood-frame walls. Energy results are believed little affected. Applies to ALL published ResStock datasets.

[Full detail upstream](https://natlabrockies.github.io/ResStock.github.io/docs/resources/explanations/Issue_Wall_Type_Especially_Maine.html)

---

### KI-024 · California Models Known Issues
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** 7 releases — see `known_issue_ids` in `catalog.json`

California warehouse models have no conditioned HVAC system, though their metadata implies one, so heating, cooling and ventilation energy is understated for that segment -- along with the emissions and bills derived from it.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/california_known_issues.html)

---

### KI-025 · California Models Known Issues
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** 6 releases — see `known_issue_ids` in `catalog.json`

California models use older DEER equipment assumptions with much higher plug and process loads than the rest of the country, which overstates interior equipment consumption and its share of savings potential. See detail_url for the magnitude by building type.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/california_known_issues.html)

---

### KI-026 · California Models Known Issues
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Will not be changed**

**Affected:** 4 releases — see `known_issue_ids` in `catalog.json`

California models summed Title 24 ventilation requirements instead of taking the maximum, roughly doubling ventilation rates and inflating heating and cooling intensity. Corrected before ComStock 2024 Release 1.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/california_known_issues.html)

---

### KI-027 · 2024 Release 2: Utility Bill and Emissions
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** `2024/comstock_amy2018_release_2`

The sampling method reuses models across locations, and utility rates and grid emissions factors from the original location were carried over rather than re-applied for the reallocated one. Affects 19 utility bill fields and 200+ emissions fields. Upstream advises not using utility bills from the aggregate files at all.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/utility_bills_emissions_known_issue.html)

---

### KI-028 · 2024 Release 2: Metadata and Annual Results Aggregate File Discrepancy
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Open**

**Affected:** `2024/comstock_amy2018_release_2`

The metadata_and_annual_results_aggregates files were built from two different weight tables, so aggregates disagree between geographic levels -- national totals differ by up to about 5% between county and state aggregation. Neither group is more correct; each is internally consistent.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/aggregate_file_discrepancy_known_issue.html)

---

### KI-029 · 2025 Release 2: Hawaii AMY2012 Weather Files
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** **Yes**
**Status: Will not be changed**

**Affected:** `2025/comstock_amy2012_release_2`

The AMY2012 weather files for Hawaii contain temperatures below freezing, which does not occur there. Every Hawaii model is affected and state heating energy is materially overstated relative to the 2018 weather releases. Upstream recommends NOT using this dataset for Hawaii analysis.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_release_2_hi_known_issue.html)

---

### KI-030 · 2025 Release 3: Heat Pump and Envelope Package Naming
**Severity:** Significant · **Identified:** 2026-08-05 · **Affects results:** No
**Status: Will not be changed**

**Affected:** `2025/comstock_amy2018_release_3`

The names of packages pkg_0003 and pkg_0004 are swapped: data labelled as one holds the results of the other. The results themselves are correct and only the label is wrong, but in.upgrade_name in the published metadata and annual results cannot be corrected. Resolve package identity from upgrades_lookup.json and measure_name_crosswalk.csv.

[Full detail upstream](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_release_3_packages_known_issue.html)

---

