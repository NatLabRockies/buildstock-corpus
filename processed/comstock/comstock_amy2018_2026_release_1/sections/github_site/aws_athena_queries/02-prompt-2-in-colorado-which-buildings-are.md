<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/aws_athena_queries.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/aws_athena_queries.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/aws_athena_queries.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/aws_athena_queries.md | section: Prompt 2: In Colorado, which buildings are responsible for the most emissions today, by building type and by size such as small, medium, and large? | lines: 33-81 -->
## Prompt 2: In Colorado, which buildings are responsible for the most emissions today, by building type and by size such as small, medium, and large?

**Query**
```
WITH CategorizedBuildings AS (
    SELECT
        "in.comstock_building_type" AS building_type,
        CASE
            WHEN "in.sqft" <= 25000 THEN 'Small'
            WHEN "in.sqft" > 25000 AND "in.sqft" <= 50000 THEN 'Medium'
            WHEN "in.sqft" > 50000 AND "in.sqft" <= 200000 THEN 'Large'
            ELSE 'Very Large'
        End AS BuildingSize,
        "calc.weighted.emissions.total_with_egrid..co2e_mmt"
    FROM
        "2023_2_metadata"
WHERE
  "in.state_name" = 'Colorado' and "upgrade" = 0
)
SELECT
building_type,
    BuildingSize,
   SUM("calc.weighted.emissions.total_with_egrid..co2e_mmt") as TotalEmissions
FROM
    CategorizedBuildings
GROUP BY
    building_type,
    BuildingSize
ORDER BY
    BuildingSize,
    TotalEmissions DESC

```
**Results**

[![](../../../assets/images/aws_athena_query_2.png)](../../../assets/images/aws_athena_query_2.png)

**Notes**

There are 8 weighted emissions columns you can choose from:
- calc.weighted.emissions.electricity.egrid_2021_subregion..co2e_mmt
- calc.weighted.emissions.electricity.lrmer_high_re_cost_15_2023_start..co2e_mmt
- calc.weighted.emissions.electricity.lrmer_low_re_cost_15_2023_start..co2e_mmt
- calc.weighted.emissions.fuel_oil..co2e_mmt
- calc.weighted.emissions.natural_gas..co2e_mmt
- calc.weighted.emissions.propane..co2e_mmt
- calc.weighted.emissions.total_with_cambium_mid_case_15y..co2e_mmt
- calc.weighted.emissions.total_with_egrid..co2e_mmt

