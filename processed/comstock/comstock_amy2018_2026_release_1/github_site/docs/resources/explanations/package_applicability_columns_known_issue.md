<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/package_applicability_columns_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/package_applicability_columns_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/package_applicability_columns_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Package Applicability Columns for Upgrade Packages pkg_0008, pkg_0010, pkg_0011 in ComStock

# Issue Report: Package Applicability Columns for Upgrade Packages pkg_0008, pkg_0010, pkg_0011 in ComStock

## Summary of Issue
In upgrades pkg_0008, pkg_0010, pkg_0011, (Packages 8, 10, and 11), the applicability columns of some measures added to the package are false for every building, even though the results include those measures.

## Status
Impacts upgrades pkg_0008 (Package 8), pkg_0010 (Package 10), and pkg_0011 (Package 11) in the below ComStock releases. Energy results are not affected. This issue will be fixed in a future ComStock dataset release.
- 2025 Release 1
- 2025 Release 2
- 2025 Release 3
- 2026 Release 1

## Details
The following applicability columns are false for every building model in the affected packages:

| **Package** | **Measure ID** | **Upgrade ID in 2026 Release 1** | **Applicability columns that are false for all buildings** |
|-------------|-------------|------------------------------------------------------------|
| Package 8   | pkg_0008    | 65          | `applicability.upgrade_add_pvwatts`                        |
| Package 10  | pkg_0010    | 67          | `applicability.exterior_wall_insulation`, `applicability.roof_insulation_aedg`, `applicability.env_new_aedg_windows` |
| Package 11  | pkg_0011    | 68          | `applicability.exterior_wall_insulation`, `applicability.roof_insulation_aedg`, `applicability.env_new_aedg_windows`, `applicability.light_led` |

In these packages, the added measures are applied only to buildings that receive the package’s demand flexibility or geothermal heat pump measure.

## Recommendations
Do not use the columns above to determine which buildings received the added measures. Use the applicability column of the package’s demand flexibility or geothermal heat pump measure to find the buildings a package was applied to.
