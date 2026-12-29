<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/package_applicability_columns_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/package_applicability_columns_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/package_applicability_columns_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/package_applicability_columns_known_issue.md | section: Details | lines: 16-26 -->
## Details
The following applicability columns are false for every building model in the affected packages:

| **Package** | **Measure ID** | **Upgrade ID in 2026 Release 1** | **Applicability columns that are false for all buildings** |
|-------------|-------------|------------------------------------------------------------|
| Package 8   | pkg_0008    | 65          | `applicability.upgrade_add_pvwatts`                        |
| Package 10  | pkg_0010    | 67          | `applicability.exterior_wall_insulation`, `applicability.roof_insulation_aedg`, `applicability.env_new_aedg_windows` |
| Package 11  | pkg_0011    | 68          | `applicability.exterior_wall_insulation`, `applicability.roof_insulation_aedg`, `applicability.env_new_aedg_windows`, `applicability.light_led` |

In these packages, the added measures are applied only to buildings that receive the package’s demand flexibility or geothermal heat pump measure.

