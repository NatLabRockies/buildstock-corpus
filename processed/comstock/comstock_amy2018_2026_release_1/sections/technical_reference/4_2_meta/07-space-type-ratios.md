<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_2_meta.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_2_meta.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_2_meta.md | section: Space Type Ratios | lines: 160-190 -->
## Space Type Ratios

A space type refers to a portion of a building that has a distinct usage, purpose, occupancy schedule, thermostat set point, etc. Most buildings have multiple space types. For example, schools typically have classrooms, hallways, restrooms, cafeterias, etc. In ComStock, each building type definition assigns a fixed ratio of space types relative to the total building floor area, and every space type is named from the space type vocabulary.

The space type vocabulary was assembled from the space-by-space categories of ASHRAE Standards 90.1 and 62.1, which already enumerate the uses of commercial space for lighting power and ventilation purposes, and from the uses the DOE prototype buildings model that those standards do not name separately. An un-qualified name such as *office*, *corridor*, or *food preparation* describes a use that behaves the same wherever it occurs, and every building type that contains it shares one record of loads, schedules, and setpoints. Where the same use is operated differently in different building types, the vocabulary carries a building-type-qualified variant—*corridor - hospital*, *food preparation - primary school*, *classroom/lecture/training - secondary school*—that has its own schedule set or loads and otherwise inherits from its base name. Each record names the ASHRAE 90.1 lighting space type, the ASHRAE 62.1 ventilation category, the equipment category, and the parametric schedule set that apply to it, which is how the space type data in the rest of this chapter is organized.

The ratios themselves were taken from the floor area breakdowns of the DOE commercial reference and prototype building models (Deru et al. 2011b), with each prototype space type mapped onto its generic space type name and prototype space types that share a use merged. The same ratios apply under the ASHRAE and DEER templates; the DEER prototype floor area breakdowns are no longer used. Certain building types have altered ratios or are a mix of building types, as described in Section “Building Type”: office subtypes with and without data centers, warehouse subtypes with different bulk storage shares, and strip malls mixed with a restaurant. Examples of space type ratios are shown in Table “Space Type Ratio Examples”. See Table “Space type ratios for every ComStock building type, subtype, and template family. Space types are space type names. A building-type-qualified name (``corridor - hospital'') carries its own schedules or loads; an unqualified name shares the stock-wide record for that use. The ``default'' space type absorbs floor area released by the minimum-area constraints, and the ``circulation'' space type is placed as a double-loaded corridor.” for the space type ratios for all building types, subtypes, and template families.

<div id="tab:space_type_ratios" data-source="tables/space_type_ratios.tex">

| **Building Type** | **Building Subtype** | **Space Type** | **Ratio** |
|:---|:---|:---|:--:|
| Small Office | default | office | 49.8% |
| Small Office | default | conference/meeting/multipurpose | 8.2% |
| Small Office | default | corridor | 12.1% |
| Small Office | default | electrical/mechanical | 2% |
| Small Office | default | lobby | 8.2% |
| Small Office | default | restroom | 4% |
| Small Office | default | stairwell | 2% |
| Small Office | default | storage | 13.6% |
| Warehouse | default | storage - warehouse - medium to bulky palletized items | 66.3% |
| Warehouse | default | storage - warehouse - smaller hand-carried items | 28.8% |
| Warehouse | default | office | 4.9% |
| Warehouse | warehouse_bulk20 | storage - warehouse - medium to bulky palletized items | 20% |
| Warehouse | warehouse_bulk20 | storage - warehouse - smaller hand-carried items | 75.1% |
| Warehouse | warehouse_bulk20 | office | 4.9% |

Space Type Ratio Examples

</div>

