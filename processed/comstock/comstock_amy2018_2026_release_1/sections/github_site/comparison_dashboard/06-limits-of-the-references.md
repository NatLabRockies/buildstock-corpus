<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/comparison_dashboard.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/comparison_dashboard.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/comparison_dashboard.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/comparison_dashboard.md | section: Limits of the References | lines: 114-134 -->
## Limits of the References

The About these comparisons tab of each dashboard gives the full description. In summary:

**CBECS 2018**

- CBECS is a sample survey. The 2018 survey data cover 6,436 buildings, with weights that represent about 5.9 million commercial buildings. Every estimate has a confidence interval, and the interval becomes wider when fewer responding buildings are behind the estimate. The intervals can be wide for one building type in one census division.
- Annual consumption comes mainly from the billing records of energy suppliers, and some of the values are imputed. End uses are modeled, not measured.
- CBECS covers buildings over 1,000 ft² that have at least half of their floor area in commercial use. The dashboard uses only the building types that ComStock models. See [Building Types Not Included in ComStock](docs/resources/explanations/building_types_not_included.md).
- The dashboard uses the CBECS public-use microdata. Tabulations from the microdata can differ slightly from the published EIA tables.

**AMI data**

- Each region is a utility or a city and covers one to eight counties, not a whole state. The regions are not a national sample. The ComStock side of each comparison uses the models in the same counties.
- The data are for electricity only.
- The recorded building type and floor area of a metered building are not always reliable. This is why the load shapes are normalized by default.
- The meter data of each region are from one year between 2016 and 2019. ComStock uses 2018 weather. The dashboard applies no weather normalization, so part of a difference can come from the weather.
- A building type is compared in a region only where enough meters report. Some building types therefore have no comparison in some regions.

Because of these limits, read the dashboard as evidence, not as a score. Agreement with both references raises confidence in that part of the model. A difference shows where to look more closely, and local data, such as city benchmarking data, are worth comparing wherever they exist. For how to weigh this evidence for a specific use case, see [Considerations for ComStock Calibration, Validation, and Uncertainty](docs/resources/explanations/comstock_calibration.md). See also [Sample Size Considerations](docs/resources/explanations/sample_size_considerations.md) and [Gas Consumption Underrepresented](docs/resources/explanations/gas_consumption_underrepresented.md).

