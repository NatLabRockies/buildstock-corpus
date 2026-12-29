<!-- comstock comstock_amy2018_2026_release_1 | upgrade_measures | measure_pdfs/86103.pdf | status: osti_pdf | source_url: https://www.nlr.gov/docs/fy24osti/86103.pdf | publication_url: https://www.nlr.gov/docs/fy24osti/86103.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: upgrade_measures/measure_pdfs/86103.md | section: 5  Output Variables | lines: 671-716 -->
## 5  Output Variables

Table 6 includes a list of output variables that are calculated in ComStock. These variables are important in terms of understanding the differences between buildings with and without the VRF DOAS measure applied. These output variables can also be used for understanding the economics of the upgrade (e.g., return on investment) if cost information (i.e., material, labor, and maintenance costs for technology implementation) is available. Output variables specific to DOAS are included in the heat recovery measure documentation.

Table 6. Output Variables Calculated from the Measure Application

| Name                                          | Description/Notes                                                                                                                                       |
|-----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| vrf_indoor_unit_count                         | number of VRF indoor units                                                                                                                              |
| vrf_outdoor_unit_count                        | number of VRF outdoor units                                                                                                                             |
| vrf_average_num_compressors                   | average number of compressors per outdoor unit, weighted by area served                                                                                 |
| vrf_average_line_length                       | Maximum piping length of VRF systems weighted by area served                                                                                            |
| vrf_average_line_height                       | Maximum piping vertical height of VRF systems weighted by area served                                                                                   |
| vrf_total_indoor_unit_cooling_capacity        | combined cooling capacity of VRF indoor units                                                                                                           |
| vrf_total_indoor_unit_heating_capacity        | combined heating capacity of VRF indoor units                                                                                                           |
| vrf_area_average_indoor_unit_cooling_capacity | average cooling capacity of VRF indoor units weighted by area served                                                                                    |
| vrf_area_average_indoor_unit_heating_capacity | average heating capacity of VRF indoor units, weighted by area served                                                                                   |
| vrf_total_outdoor_unit_cooling_capacity       | combined cooling capacity of VRF outdoor units                                                                                                          |
| vrf_total_outdoor_unit_heating_capacity       | combined heating capacity of VRF outdoor units                                                                                                          |
| vrf_average_outdoor_unit_cooling_capacity     | average cooling capacity of VRF outdoor units weighted by area served                                                                                   |
| vrf_average_outdoor_unit_heating_capacity     | average heating capacity of VRF outdoor units weighted by area served                                                                                   |
| vrf_total_cooling_load                        | total cooling load served by VRF equipment                                                                                                              |
| vrf_total_heating_load                        | total heating load served by VRF equipment                                                                                                              |
| vrf_total_heat_recovery                       | total heat recovery of VRF equipment                                                                                                                    |
| vrf_heating_fraction_supplemental             | fraction of total heating load supplied by VRF supplemental/backup/auxiliary heating coils against total heating load supplied by VRF heat pump heating |
| vrf_heating_total_supplemental_load           | total heating load supplied by VRF supplemental/backup/auxiliary heating coils                                                                          |
| vrf_heating_total_supplemental_load_electric  | total heating load supplied by VRF supplemental/backup/auxiliary heating electric coils                                                                 |
| vrf_heating_total_supplemental_load_gas       | total heating load supplied by VRF supplemental/backup/auxiliary heating gas coils                                                                      |
| vrf_heating_total_supplemental_electric       | total VRF supplemental/backup/auxiliary heating coil electric use                                                                                       |
| vrf_heating_total_supplemental_gas            | total VRF supplemental/backup/auxiliary heating coil gas use                                                                                            |
| vrf_cooling_average_cop                       | annual average COP of VRF cooling equipment weighted by load                                                                                            |

| vrf_heating_average_cop       | annual average COP of VRF heating equipment weighted by load                                                                  |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| vrf_heating_average_total_cop | annual average COP of VRF heating equipment including defrost energy and crankcase heating weighted by total VRF heating load |
| vrf_cooling_design_cop        | design COP of VRF cooling equipment weighted by load                                                                          |
| vrf_cooling_design_cop_35f    | design COP of VRF cooling equipment at 35°F weighted by load                                                                  |
| vrf_cooling_design_cop_60f    | design COP of VRF cooling equipment at 60°F weighted by load                                                                  |
| vrf_cooling_design_cop_85f    | design COP of VRF cooling equipment at 185°F weighted by load                                                                 |
| vrf_cooling_design_cop_110f   | design COP of VRF cooling equipment at 110°F weighted by load                                                                 |
| vrf_heating_design_cop        | design COP of VRF heating equipment weighted by load                                                                          |
| vrf_heating_design_cop_0f     | design COP of VRF heating equipment at 0°F weighted by load                                                                   |
| vrf_heating_design_cop_20f    | design COP of VRF heating equipment at 20°F weighted by load                                                                  |
| vrf_heating_design_cop_40f    | design COP of VRF heating equipment at 40°F weighted by load                                                                  |
| vrf_temperature_type          | outdoor temperature type used for VRF heating EIR performance curves, either drybulb or wetbulb                               |

