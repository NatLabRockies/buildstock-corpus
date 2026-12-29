<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_4_geometry.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_4_geometry.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_4_geometry.md | section: Space Programming and Thermal Zoning | lines: 118-169 -->
## Space Programming and Thermal Zoning

As described above, all ComStock building models are a rectangular prism with a prescribed aspect ratio, floor area, etc. Within each building, there are one or more space types, as described in Section “Space Type Ratios”. Space types are represented within the rectangular geometry as “slices” through the building that correspond to the floor area fractions of each space type. This is shown in Figure “Example building geometry colored by (a) space type and (b) zone.”(a). The space type flagged as the circulation space type in the building type definition is placed as a double-loaded corridor between the other slices rather than as a slice of its own. Space types that are exhausted (kitchens, laundries, restrooms) are sliced next to the space type that supplies their makeup air.

In very small buildings, slicing every space type in the definition would produce spaces that are unrealistically small and narrow for space types that make up only a small fraction of the building. Each space type category therefore carries a minimum floor area, below which the space type is not created and its floor area is absorbed by the space type flagged as the building type’s default. Storage rooms, laundries, lobbies, corridors, restrooms, and mechanical rooms are dropped first; conference rooms, kitchens, dining rooms, and gymnasia next; and classrooms, patient and exam rooms, guest rooms, and retail sales floors are never dropped while any other space type is below its minimum. The consequence is that the smallest buildings in the stock are modeled with fewer, larger spaces than their building type definition lists, and the loads of a dropped space type are not represented in that building.

For larger buildings where the length and width are both greater than 37.5 feet, each space type is divided into core-and-perimeter thermal zones with a 15-foot depth (Figure “Example building geometry colored by (a) space type and (b) zone.”(b)). Notice that the space types adjacent to the shorter ends of the building are each broken into six thermal zones, whereas the space types in the center of the building are each broken into three thermal zones. In multistory buildings, space types are often found on more than one floor, and in some cases, a floor will be a single space type. Buildings with three or more stories are modeled with a ground story, one mid story that carries a zone multiplier for the identical stories between the ground and top stories, and a top story, so that the number of thermal zones does not grow with the number of stories; the floors and ceilings between multiplied stories are adiabatic. The downside to this thermal zoning approach is that thermal zones—and, as a follow-on, the HVAC systems that serve them—may be unrealistically small or large for certain geometry and building type combinations.

<figure id="fig:geometry_by_space_type_and_zone">
<img src="figures/geometry_by_space_type_and_zone.png" style="width:100.0%" />
<figcaption>Example building geometry colored by (a) space type and (b) zone.</figcaption>
</figure>

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-aha_annual_survey_2022" class="csl-entry">

American Hospital Association. 2022. *AHA Annual Survey*. Data set, Health Forum LLC.

</div>

<div id="ref-guidehouse_nfrc_window_report" class="csl-entry">

Ciraulo, Rebecca, Valerie Nubbe, Sasha Wedekind, Chelsea Jean-Michel, and Jared Stanley. 2021. *Commercial Fenestration Market Study*. Guidehouse Inc.

</div>

<div id="ref-costar" class="csl-entry">

CoStar. 2018. *CoStar Property - Commercial Property Research and Information*. <a href="http://www.costar.com/products/costar-property-professional" class="uri">Http://www.costar.com/products/costar-property-professional</a>.

</div>

<div id="ref-deru_2011" class="csl-entry">

Deru, M, K Field, D Studer, et al. 2011. *U.s. Department of Energy Commercial Reference Building Models of the National Building Stock*. NREL/TP-5500-46861. National Renewable Energy Laboratory. <https://www.nrel.gov/docs/fy11osti/46861.pdf>.

</div>

<div id="ref-hsip" class="csl-entry">

U.S. Department of Homeland Security. 2012. *Homeland Security Infrastructure Program*. <a href="https://hifld-geoplatform.hub.arcgis.com/" class="uri">Https://hifld-geoplatform.hub.arcgis.com/</a>.

</div>

<div id="ref-eia2012cbecs" class="csl-entry">

U.S. Energy Information Administration. 2012. *2012 Commercial Building Energy Consumption Survey (CBECS)*. Http://www.eia.doe.gov/emeu/cbecs/.

</div>

</div>
