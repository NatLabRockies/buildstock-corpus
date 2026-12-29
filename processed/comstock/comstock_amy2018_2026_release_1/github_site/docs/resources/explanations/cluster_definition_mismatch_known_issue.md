<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/cluster_definition_mismatch_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/cluster_definition_mismatch_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/cluster_definition_mismatch_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Cluster ID and Name Mismatch in 100 Counties in ComStock 2026 Release 1

# Issue Report: Cluster ID and Name Mismatch in 100 Counties in ComStock 2026 Release 1

## Summary of Issue
In 100 counties, `in.cluster_id` and `in.cluster_name` differ from the published cluster definition (`geographic_information/stock_cluster_definition_2023.06.27.csv` on OEDI). No energy results are affected.

## Status
Impacts `in.cluster_id` and `in.cluster_name` in the files under `metadata_and_annual_results/by_state_and_county` in ComStock 2026 Release 1. The 100 counties hold about 0.9% of the buildings and 0.8% of the floor area in the baseline. This issue will be fixed in a future ComStock dataset release.

## Details
The two columns follow the lookup table (`geographic_information/spatial_tract_lookup_table_publish_v10.csv` on OEDI). The lookup table has the 88 published clusters and nine more, each a part of one published cluster. For example, 13 counties of Colorado’s eastern plains are cluster 8 (Colorado Eastern Plains) in the lookup table and cluster 17 (Rural Lower Midwest and High Plains) in the cluster definition. Four Texas counties (Victoria, Nueces, Goliad, and San Patricio) are in cluster 44 in the lookup table, where the cluster definition has cluster 58.

The 100 counties are in Colorado (24), Oklahoma (23), Texas (16), Virginia (12), Missouri (7), Minnesota (5), Maryland (3), North Dakota (3), Vermont (3), South Dakota (2), Maine (1), and Wisconsin (1).

## Recommendations
To use the published clusters for these counties, look up a building’s county (`in.nhgis_county_gisjoin`) in the `gisjoin` column of the cluster definition.
