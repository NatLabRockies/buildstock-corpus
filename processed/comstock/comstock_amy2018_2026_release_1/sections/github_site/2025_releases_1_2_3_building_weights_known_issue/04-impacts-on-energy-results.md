<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md | section: Impacts on Energy Results | lines: 17-68 -->
## Impacts on Energy Results
Table 1 summarizes how much the issue overstates national totals, based on internal testing that compared results with and without the fix. Natural gas and propane are overstated more than electricity, because several of the most affected states have cold climates and higher heating loads.

*Table 1. Estimated overstatement of U.S. commercial building totals with the issue*

| **National total**              | **Overstatement with the issue** |
|---------------------------------|----------------------------------|
| Number of buildings represented | +5.7%                            |
| Floor area                      | +5.4%                            |
| Electricity                     | +5.5%                            |
| Natural gas                     | +7.1%                            |
| Propane                         | +10.5%                           |
| Fuel oil                        | +2.3%                            |
| **Total site energy**           | **+6.0%**                        |
| Electricity bills               | +5.0%                            |
| **Total utility bills**         | **+5.1%**                        |

*These estimates come from internal test simulations that use a newer building sample than the 2025 releases. They show the approximate size of the issue, not exact corrections to the published values.*

The issue does not affect all states equally (Table 2). Twenty-four states, including California, New York, Florida, and Pennsylvania, are not affected at all. In the most affected states, one utility that serves two states covers a large share of the state’s floor area: Idaho Power in Idaho, Dominion in Virginia, Northern States Power in North and South Dakota, Wisconsin Electric in Wisconsin, MidAmerican Energy in Iowa, and Kansas City Power & Light in Kansas and Missouri. National totals by building type are overstated by a similar amount for every type (about 5–7% in floor area), because the issue depends on location rather than building type.

*Table 2. Estimated overstatement of floor area and site energy by state with the issue*

| **State**                                                                | **Floor area overstated** | **Site energy overstated** |
|--------------------------------------------------------------------------|---------------------------|----------------------------|
| Idaho                                                                    | +76.4%                    | +73.4%                     |
| Virginia                                                                 | +66.0%                    | +66.7%                     |
| North Dakota                                                             | +63.8%                    | +61.2%                     |
| South Dakota                                                             | +51.8%                    | +50.7%                     |
| Wisconsin                                                                | +46.5%                    | +44.2%                     |
| Iowa                                                                     | +38.6%                    | +35.3%                     |
| Kansas                                                                   | +30.9%                    | +26.9%                     |
| Missouri                                                                 | +19.9%                    | +19.6%                     |
| Indiana                                                                  | +19.4%                    | +20.2%                     |
| New Mexico                                                               | +16.2%                    | +16.0%                     |
| Washington                                                               | +8.9%                     | +11.7%                     |
| Oregon                                                                   | +8.5%                     | +11.0%                     |
| Arkansas                                                                 | +7.5%                     | +7.6%                      |
| Utah                                                                     | +4.0%                     | +5.3%                      |
| Texas                                                                    | +2.9%                     | +3.3%                      |
| Michigan                                                                 | +2.2%                     | +2.5%                      |
| Minnesota                                                                | +1.7%                     | +2.4%                      |
| Montana                                                                  | +1.5%                     | +1.4%                      |
| Nevada                                                                   | +1.4%                     | +1.7%                      |
| Illinois                                                                 | +1.3%                     | +1.5%                      |
| Ohio, Nebraska, Mississippi, Arizona, North Carolina, Tennessee, Georgia | Less than 1%              | Less than 1%               |
| All other states and the District of Columbia                            | Not affected              | Not affected               |

*Source: internal test simulations, as in Table 1.*

The issue also affects comparisons with CBECS. In internal testing, national electricity consumption appeared 18.7% above CBECS with the issue and is 12.5% above after the fix. National natural gas consumption appeared 0.7% below CBECS with the issue and is 7.3% below after the fix. Because these values were produced during testing runs, they do not represent official comparisons between releases.

