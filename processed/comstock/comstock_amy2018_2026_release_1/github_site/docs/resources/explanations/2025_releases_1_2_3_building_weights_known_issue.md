<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Overstated Building Weights in ComStock 2025 Releases 1, 2, and 3

# Issue Report: Overstated Building Weights in ComStock 2025 Releases 1, 2, and 3

## Summary of Issue
In ComStock 2025 Releases 1, 2, and 3, a postprocessing error counted some buildings two or three times in the published results. Nationally, this overstates the number of buildings, floor area, and energy consumption by about 5–6%. The overstatement is concentrated in about half of the states, with impacts ranging from less than 1% to 76%.

## Status
Impacts the building weights, and the weighted energy, floor area, and utility bill totals built from them, in 27 states in ComStock 2025 Releases 1, 2, and 3 (including 2025 Release 2 with both 2018 Weather and 2012 Weather). The other 24 states (counting the District of Columbia) are not affected. This issue will be fixed in the next ComStock dataset release.

## Details
ComStock assigns each building model a weight representing the number of real buildings it stands for, scaled so that total floor area by building type matches the 2018 Commercial Buildings Energy Consumption Survey (CBECS) (see explanation titled [*Sampling and Weighting in ComStock*](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/sampling_and_weighting.html) for more detail). When the published results were prepared, utility bills were matched to buildings by utility but not by state. Buildings served by a utility that operates in more than one state of the same ComStock sampling region were copied once for each state, and each copy kept its full weight. For example, Idaho Power serves both Idaho and Oregon, so buildings in its territory were counted twice, and Idaho’s total floor area is overstated by about 76% (Idaho is the most impacted state).

The building simulations themselves are correct, and each building model’s energy use intensity (EUI) is not affected. However, in the affected states the weights are too high, so totals built from them are overstated: building counts, floor area, energy consumption, utility bills, and emissions.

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

## Utility Bills
Electricity bills are affected in two additional ways. First, the duplicated entries described above carry the electricity bill calculated for the other state, which uses that state’s historical electricity price increases. Second, for utilities that serve more than one state, electricity bills were calculated using the utility’s rates from all of the states it serves, not just the building’s own state. For example, buildings in PacifiCorp’s Utah territory were billed under PacifiCorp’s Oregon, Washington, Wyoming, California, and Idaho rates as well as its Utah rates. Internal testing estimates that using each state’s own rates changes national electricity bills by only about 0.3%, but changes bills for some utilities by much more: about 15% higher for Dominion in Virginia, 36% higher for Northern States Power in Minnesota, and 15% lower for PacifiCorp in Utah.

## Affected Files and Upgrade Results
The issue affects the files on the Open Energy Data Initiative (OEDI) data lake that apply building weights, for the baseline and for every upgrade. This includes the metadata and annual results files, both the full files and the aggregate files by state, county, and PUMA.

In these files, the weight field and any weighted totals (building counts, floor area, energy consumption, utility bills, and emissions) are overstated in the affected states. EUIs, per-square-foot results, and the energy results of each individual building model are not affected.

For upgrade measures, total (weighted) energy and bill savings in the affected states are overstated by about the same amount as the baseline totals. Percent savings and savings per square foot are much less affected. Upgrade bill savings will also change slightly in future releases, because upgrades and their baselines will both be billed under the building’s own state’s rates.

The Data Viewer is also affected. In the affected states, it shows overstated energy consumption, floor area, and building counts for both annual and timeseries results, by about the amounts in Table 2. The shape of the load profiles, and results for the 24 unaffected states, are not affected. Results shown per square foot or per building are much less affected than totals.

## Recommendations
This issue will be fixed in the next ComStock dataset release (expected December 2026), and we recommend using the latest ComStock dataset release once it is available. Updating is most important for:
- State, county, or PUMA analyses in the affected states listed in Table 2, especially Idaho, Virginia, North Dakota, South Dakota, Wisconsin, Iowa, Kansas, Missouri, Indiana, and New Mexico
- Analyses of total building counts, floor area, energy consumption, utility bills, emissions, or upgrade savings, including national totals, which are overstated by about 5–6%
- Comparisons of ComStock totals with CBECS or other benchmarks
- Electricity bill analyses for buildings served by utilities that operate in more than one state

Analyses limited to the 24 unaffected states, and analyses based on EUIs or percent savings, are much less affected by this issue.
