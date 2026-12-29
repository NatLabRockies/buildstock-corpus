<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/aws_athena_queries.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/aws_athena_queries.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/aws_athena_queries.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/aws_athena_queries.md | section: Prompt 4: How much energy could schools in Colorado save by installing heat pumps? | lines: 104-115 -->
## Prompt 4: How much energy could schools in Colorado save by installing heat pumps?

**Query**
```
SELECT SUM("calc.weighted.savings.site_energy.total.energy_consumption..tbtu") AS total_energy_savings
FROM "2023_2_metadata"
WHERE
"in.state_name" = 'Colorado' and "upgrade" = 2 and "in.comstock_building_type_group" = 'Education'
```
**Results**

[![](../../../assets/images/aws_athena_query_4.png)](../../../assets/images/aws_athena_query_4.png)
