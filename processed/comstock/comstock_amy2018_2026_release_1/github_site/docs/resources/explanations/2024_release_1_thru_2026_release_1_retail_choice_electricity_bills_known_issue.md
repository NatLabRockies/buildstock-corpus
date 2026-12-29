<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Underestimated Electricity Bills in Retail Choice States in ComStock

# Issue Report: Underestimated Electricity Bills in Retail Choice States in ComStock

## Summary of Issue
ComStock electricity bill results are too low for commercial buildings in states where customers can choose their electricity supplier (retail choice states). Many of the utility rates ComStock uses in these states include only the utility’s delivery charges and omit the charge for the electricity itself (supply). On average, bills in these states are about 38% below the 2022 average commercial electricity prices published by the U.S. Energy Information Administration (EIA).

## Status
Impacts ComStock electricity bills, and bill savings calculated from them, in the 12 retail choice states and the District of Columbia: Connecticut, Delaware, Illinois, Maine, Maryland, Massachusetts, New Hampshire, New Jersey, New York, Ohio, Pennsylvania, Rhode Island, and the District of Columbia. Bills in the other 38 states are not affected, and neither are energy use results. This issue affects the following ComStock dataset releases and will be fixed in a future release:
- 2024 Release 1
- 2024 Release 2
- 2025 Release 1
- 2025 Release 2
- 2025 Release 3
- 2026 Release 1

## Details
ComStock calculates electricity bills using utility rates from the Utility Rate Database (URDB). In retail choice states, many of the rates in the URDB cover only the delivery portion of a customer’s bill (the distribution utility’s charges). The supply charge, which customers pay to their chosen supplier or to the utility’s default service, is not included. Because supply is charged per kWh, the missing charges fall in the energy charge and flat demand charge portions of the bill, and total electricity bills come out too low.

Buildings with no matching utility rate are billed at the state average price, which matches EIA by design. Some states therefore look less affected than they are. For example, this applies to 68% of electricity use in Maine and 39% in New Hampshire.

About 15% of U.S. commercial buildings by count, 17% of floor area, and 16% of commercial electricity use are in the 12 retail choice states and DC. Within those states, about 72% of buildings by count (66% of electricity use) are affected.

## Impacts on Energy Results
Energy use results are not affected. The issue affects only bills and the bill savings derived from them. Table 1 compares ComStock’s average electricity bill per kWh with EIA’s 2022 average commercial price by state, based on a 2026 Release 1 baseline test run with an 8,600-building sample. Key findings:
- In the affected states, ComStock’s average electricity bill is 8.8¢/kWh, compared with 14.2¢/kWh from EIA, about 38% too low.
- The missing supply charges add up to about $9–10 billion a year, roughly a third of what these buildings actually pay for electricity and about 10% of ComStock’s national commercial electricity bill total.
- Other states are close to EIA (12.3 vs. 12.6¢/kWh), so the national average is 11.5 vs. 12.6¢/kWh (9% low).
- The largest gaps are in New Jersey (66% low), the District of Columbia (63% low), and Pennsylvania (51% low).

*Table 1. Electricity bill per kWh by state, ComStock baseline vs. EIA*

| **State**                | **Electricity use (TWh)** | **EIA 2022 average (¢/kWh)** | **ComStock (¢/kWh)** | **ComStock vs. EIA** |
|--------------------------|---------------------------|------------------------------|----------------------|----------------------|
| New Jersey               | 15.7                      | 13.9                         | 4.7                  | −66%                 |
| District of Columbia     | 9.8                       | 15.5                         | 5.8                  | −63%                 |
| Pennsylvania             | 30.0                      | 10.8                         | 5.2                  | −51%                 |
| Maryland                 | 15.4                      | 12.7                         | 7.7                  | −40%                 |
| Massachusetts            | 15.7                      | 18.8                         | 11.4                 | −39%                 |
| Illinois                 | 24.9                      | 11.7                         | 7.5                  | −36%                 |
| Connecticut              | 6.5                       | 18.6                         | 12.5                 | −33%                 |
| New York                 | 48.6                      | 18.3                         | 12.5                 | −32%                 |
| Maine                    | 2.2                       | 15.5                         | 11.0                 | −29%                 |
| Delaware                 | 1.2                       | 11.1                         | 7.8                  | −29%                 |
| Ohio                     | 33.9                      | 10.5                         | 8.3                  | −22%                 |
| Rhode Island             | 1.3                       | 16.2                         | 13.1                 | −19%                 |
| New Hampshire            | 2.3                       | 18.7                         | 17.1                 | −9%                  |
| **12 states + DC**       | **208**                   | **14.2**                     | **8.8**              | **−38%**             |
| All other states         | 671                       | 12.6                         | 12.3                 | −3%                  |
| **United States**        | **879**                   | **12.6**                     | **11.5**             | **−9%**              |

*Source: EIA Electric Power Monthly, February 2023, Table 5.6.B (average price of electricity to commercial customers, 2022). ComStock values are stock-weighted electricity bills divided by electricity use. ComStock values are from internal test simulations and show the approximate size of the issue, not exact corrections to published values.*

## Affected Fields and Upgrade Results
In the affected states, the following URDB-based electricity bill fields are impacted:
- Electricity bills (`out.utility_bills.electricity_bill_min`, `_max`, `_median_low`, `_median_high`, and `_mean`, in USD)
- Electricity bill components where supply charges belong (`out.utility_bills.electricity_energycharge_bill_*` and `out.utility_bills.electricity_demandcharge_flat_bill_*`)
- Total bills (`out.utility_bills.total_bill_mean..usd`)
- Bill savings for upgrades calculated from these fields. Because supply is charged per kWh, electricity savings in these states are also undervalued.

Not affected are energy use results, the state average bill fields (`electricity_bill_state_average`) and the natural gas, propane, and fuel oil bills, and bills in the other 38 states.

## Recommendations
Until this is fixed in a future release, we recommend not using the ComStock electricity bill results (`out.utility_bills.electricity_*` and `out.utility_bills.total_bill_mean`), or bill savings calculated from them, for buildings in the affected states. Any analysis that relies on ComStock electricity bills or bill savings in these states is affected. Analyses limited to the other 38 states, or to energy use, are not.

If you need detailed electricity rate analysis with ComStock or ResStock results, such as specific tariffs, supply options, or rate design scenarios, consider the BuildStock Rate Impact Calculator, available soon at [https://github.com/natlabRockies/buildstock-rate-impact-calculator](https://github.com/natlabRockies/buildstock-rate-impact-calculator).
