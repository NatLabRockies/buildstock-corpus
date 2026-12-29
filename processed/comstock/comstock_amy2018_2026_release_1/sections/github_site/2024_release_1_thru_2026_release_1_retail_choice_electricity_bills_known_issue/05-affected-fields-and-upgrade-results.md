<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md | section: Affected Fields and Upgrade Results | lines: 55-63 -->
## Affected Fields and Upgrade Results
In the affected states, the following URDB-based electricity bill fields are impacted:
- Electricity bills (`out.utility_bills.electricity_bill_min`, `_max`, `_median_low`, `_median_high`, and `_mean`, in USD)
- Electricity bill components where supply charges belong (`out.utility_bills.electricity_energycharge_bill_*` and `out.utility_bills.electricity_demandcharge_flat_bill_*`)
- Total bills (`out.utility_bills.total_bill_mean..usd`)
- Bill savings for upgrades calculated from these fields. Because supply is charged per kWh, electricity savings in these states are also undervalued.

Not affected are energy use results, the state average bill fields (`electricity_bill_state_average`) and the natural gas, propane, and fuel oil bills, and bills in the other 38 states.

