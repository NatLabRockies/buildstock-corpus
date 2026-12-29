<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/aws_athena_queries.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/aws_athena_queries.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/aws_athena_queries.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/aws_athena_queries.md | section: Prompt 1: How many buildings exist in the county of Denver, by type and size? | lines: 7-32 -->
## Prompt 1: How many buildings exist in the county of Denver, by type and size?

**Query**
```
SELECT
  "in.comstock_building_type_group" AS building_type,
  SUM("calc.weighted.sqft") AS total_size_sqft,
  SUM("weight") AS total_building_count
FROM
  "2023_2_metadata"
WHERE
  "in.state_name" = 'Colorado'and "upgrade" = 0
GROUP BY
  "in.comstock_building_type_group"
ORDER BY
  "in.comstock_building_type_group";
```
**Results**<br>

[![](../../../assets/images/aws_athena_query_1.png)](../../../assets/images/aws_athena_query_1.png)

**Notes**<br>

- There are two different options that can be used as building type: 1) "in.comstock_building_type_group" and 2) "in.comstock_building_type".
- There are also different options for the sqft column. You could choose “calc.weighted.sqft” or “in.sqft". Because we say "in Colorado," we recommend selecting the weighted column.

