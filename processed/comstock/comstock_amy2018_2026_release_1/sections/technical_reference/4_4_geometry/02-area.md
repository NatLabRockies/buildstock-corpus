<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_4_geometry.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_4_geometry.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_4_geometry.md | section: Area | lines: 13-23 -->
## Area

Building floor area is assigned to each model through the sampling process. Probability distributions were generated using CoStar (CoStar 2018) for most building types. HSIP (U.S. Department of Homeland Security 2012) was used for schools and the AHA Annual Survey (American Hospital Association 2022) for hospitals (Section “Data Sources”), as neither are well represented in CoStar.

Figure “Distribution of rentable area by building type. The x-axis represents rentable area (square feet), and the y-axis represents the fraction of the building stock.” shows the breakdown of each building type in the national building stock by building size category (referred to as “rentable area”). Notice that the categories are presented as ranges. At this time, ComStock uses the area in the middle of the range, with the exception of "\_1000" and "over_1mil," which use 1000 square feet and 1 million square feet, respectively. This method could be improved by adding variability to the building areas by selecting a variety of areas within the range.

<figure id="fig:area_dist">
<img src="figures/area_dist.png" style="width:94.0%" />
<figcaption>Distribution of rentable area by building type. The x-axis represents rentable area (square feet), and the y-axis represents the fraction of the building stock.</figcaption>
</figure>

