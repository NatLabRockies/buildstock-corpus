<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_9_hvac.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_9_hvac.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_9_hvac.md | section: HVAC System Types Probability Distributions | lines: 48-102 -->
## HVAC System Types Probability Distributions

Each ComStock model is assigned a comprehensive HVAC system type. The full list of ComStock HVAC system types is shown in Table “Fuel Type Category for ComStock HVAC System Types”. HVAC system types are assigned to ComStock models through sampling informed by representative probability distributions. These probability distributions depend on building type, census division, and heating fuel type. For example, the distributions provide the fraction of gas-heated retail buildings in the West North Central Census Division that use each HVAC system type from Table “Fuel Type Category for ComStock HVAC System Types”. The probability distributions are derived from CBECS 2012 microdata, which include data on building type, census division, heating fuel type, and HVAC system type.

<div id="tab:hvac_system_heating_fuel_categories" data-source="tables/hvac_system_heating_fuel_categories.tex">

| **HVAC System Type** | **Heating Fuel Category** |
|:---|:---|
| DOAS with fan coil air-cooled chiller with boiler | Fuel |
| DOAS with fan coil chiller with baseboard electric | Electricity |
| DOAS with fan coil chiller with boiler | Fuel |
| DOAS with fan coil chiller with district hot water | District_Heating |
| DOAS with fan coil district chilled water with baseboard electric | Electricity |
| DOAS with fan coil district chilled water with district hot water | District_Heating |
| DOAS with water source heat pumps cooling tower with boiler | Fuel |
| DOAS with water source heat pumps with ground source heat pump | Electricity |
| PSZ-AC with district hot water | District_Heating |
| PSZ-AC with electric coil | Electricity |
| PSZ-AC with gas boiler | Fuel |
| PSZ-AC with gas coil | Fuel |
| PSZ-HP | Electricity |
| PTAC with electric coil | Electricity |
| PTAC with gas boiler | Fuel |
| PTAC with gas coil | Fuel |
| PTHP | Electricity |
| PVAV with PFP boxes | Electricity |
| PVAV with district hot water reheat | District_Heating |
| PVAV with gas boiler reheat | Fuel |
| PVAV with gas heat with electric reheat | Fuel |
| Residential AC with residential forced air furnace | Fuel |
| Residential forced air furnace | Fuel |
| VAV air-cooled chiller with PFP boxes | Electricity |
| VAV air-cooled chiller with district hot water reheat | District_Heating |
| VAV air-cooled chiller with gas boiler reheat | Fuel |
| VAV chiller with PFP boxes | Electricity |
| VAV chiller with district hot water reheat | District_Heating |
| VAV chiller with gas boiler reheat | Fuel |
| VAV district chilled water with district hot water reheat | District_Heating |

Fuel Type Category for ComStock HVAC System Types

</div>

### CBECS HVAC System Type Analysis

To derive probability distributions of HVAC system types from the CBECS data, we first assigned one of the comprehensive ComStock HVAC system types shown in Table “Fuel Type Category for ComStock HVAC System Types” to the CBECS microdata samples. Historically, this analysis was based solely on the CBECS 2012 data set; however, our updated methodology now integrates data from both the CBECS 2012 and CBECS 2018 data sets. To combine these data sources, we apply a weighted average based on the number of samples from each data set to ensure appropriate representation.

CBECS includes questions regarding the primary HVAC system type of the building; however, it also contains dozens of additional questions about HVAC system components, fuel types, and technologies. In several cases, these responses may conflict with one another, making it difficult to derive a deterministic HVAC system type for the CBECS building samples. Interpretation of the numerous HVAC characteristics into a complete HVAC system type needed for energy modeling involves user discretion and judgment. On multiple occasions, the combinations of survey responses related to the HVAC system were questionable, incomplete, or conflicting based on engineering judgment. This could be due to the survey respondent lacking information about the nuances of the building’s HVAC system, the survey respondent skipping relevant questions, or the building having multiple system types, perhaps due to various activities in the building or retrofits and expansions over time. Any of these issues could create a combination of equipment for a CBECS sample that would be difficult to translate into a single, comprehensive HVAC system type without firsthand knowledge of the building. Thus, reliably discerning an HVAC system type from the survey questions can be challenging for some of the CBECS samples and requires some degree of assumption.

Based on survey responses, some CBECS samples appear to utilize multiple types of HVAC systems. For example, one sample responded affirmatively to having a chiller, packaged terminal air conditioners (PTACs), heat pumps, and a swamp cooler. However, there is no indication as to the fraction of the building serving each system type in the survey. Additionally, ComStock is not trying to model buildings with several HVAC system types. To address this, we needed to determine prioritization rules when multiple system types for a single CBECS sample appeared to be prevalent. To achieve this, we grouped systems into the following four categories: VAVs, single-zone RTU, DOAS with zone terminal units (e.g., DOAS with heat pumps, VRF), and miscellaneous single-zone equipment.

There were several cases where the assigned HVAC system for a CBECS sample was unlikely given the size and type of the building. For example, only a small percentage of small office buildings would be expected to use large, multi-zone VAV systems. Similarly, only a small percentage of very large office buildings would be expected to use single-zone RTUs or zone terminal equipment with no DOAS. To address this, we introduced "size bins" to our distributions to ensure system types were correctly assigned based on building size. These size bins were incorporated into the sampling methodology, described in Section chap:3_sampling, to further refine system type assignments and improve the alignment between system types and building characteristics. Additional heating-only system types were assigned to building zones whose thermostat setpoints (see “Thermostat Set Points”) described heating-only operation. This primarily affected warehouse buildings in California, representing approximately 13% of the total stock warehouse floor area, which moved from the primary system type to heating-only gas unit heaters or electric baseboard systems, depending on primary heating fuel source.

Overall, we produced 1,162 probability distributions from the combined CBECS 2012 and 2018 HVAC analysis, with dependencies based on building type, size bin, heating fuel, and census region. These distributions are used with the ComStock sampling process, described in Section chap:3_sampling, which ensures that HVAC system types are applied to the correct proportion of models. The prevalence of each HVAC system type in ComStock for all building types is shown in Figure “Prevalence of ComStock HVAC system types by total stock floor area; all building types.” through Figure “Prevalence of ComStock HVAC system types by total stock floor area; warehouses.”.

