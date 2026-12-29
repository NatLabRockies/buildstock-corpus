<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/humidification_electricity_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/humidification_electricity_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/humidification_electricity_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Humidification Electricity Missing from End Use Columns in ComStock 2026 Release 1

# Issue Report: Humidification Electricity Missing from End Use Columns in ComStock 2026 Release 1

## Summary of Issue
In ComStock, humidification electricity is included in electricity totals but has no end-use column. For buildings with humidification, the electricity end uses sum to less than the building’s total electricity.

## Status
Impacts about 1,800 large office models in ComStock 2026 Release 1, in both the annual results and the timeseries. This issue will be fixed in a future ComStock dataset release.

## Details
Humidification electricity is counted in the electricity totals, but it is not reported under any electricity end use. The difference between a building’s total electricity and the sum of its end uses is therefore the humidification electricity.

## Impacts on Energy Results
The impact is small. In the baseline, humidification is about 0.0006% of the stock’s electricity and at most 0.8% of any one building model’s electricity. Totals are correct; only the end-use breakdown is incomplete.

## Recommendations
Use total electricity columns when a complete total is needed. Expect end-use sums to be slightly below the total for large offices with humidification.
