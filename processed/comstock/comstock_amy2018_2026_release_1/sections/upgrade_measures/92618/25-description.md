<!-- comstock comstock_amy2018_2026_release_1 | upgrade_measures | measure_pdfs/92618.pdf | status: osti_pdf | source_url: https://www.nlr.gov/docs/fy25osti/92618.pdf | publication_url: https://www.nlr.gov/docs/fy25osti/92618.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: upgrade_measures/measure_pdfs/92618.md | section: Description | lines: 336-362 -->
## Description

|                                                             | temperature, below which the heat pump heating will be disabled (°C)                                          |
|-------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| stat.dx_heating_average_total_cop..COP                      | Average effective COP of DX heating. This includes energy from the defrost cycle and any supplemental heating |
| stat.dx_heating_capacity_at_XXF..kBtu_per_hr                | Average available heat pump capacity at a given temperature (kBtu/h)                                          |
| stat.dx_heating_capacity_at_rated..kBtu_per_hr              | Average available heat pump capacity at rated temperature (47°F)                                              |
| stat.dx_heating_design_cop..COP                             | Average design COP of heat pumps                                                                              |
| stat.dx_heating_design_cop_XXf..COP                         | Heat pump COP at a given temperature, or rated conditions (47°F)                                              |
| stat.dx_heating_fraction_electric_defrost                   | Fraction of heat pump electric defrost energy to DX heating energy                                            |
| stat.dx_heating_fraction_electric_supplemental              | Fraction of heat pump electric supplemental heating energy to DX heating energy                               |
| stat.dx_heating_supplemental_capacity_electric..kBtu_per_hr | Electric coil supplemental heating capacity (kBtu/h)                                                          |
| stat.dx_heating_supplemental_capacity_gas..kBtu_per_hr      | Gas coil supplemental heating capacity (kBtu/h)                                                               |
| stat.dx_heating_supplemental_capacity..kBtu_per_hr          | Total (gas or electric) supplemental heating capacity (kBtu/h)                                                |
| stat.dx_heating_fraction_supplemental                       | Fraction of heat pump heating energy from supplemental heating                                                |
| stat.dx_heating_total_dx_electric..J                        | Total heat pump heating electric load (Joules)                                                                |
| stat.dx_heating_total_dx_load..J                            | Total heat pump heating load (J)                                                                              |
| stat.dx_heating_total_load..J                               | Total heat pump system heating load (J)                                                                       |
| stat.dx_heating_total_supplemental_load_gas..J              | Total heating output energy from gas supplemental coil (J)                                                    |

| Upgrade   | Variable Name                                       | Description                                                           |
|-----------|-----------------------------------------------------|-----------------------------------------------------------------------|
|           | stat.dx_heating_total_supplemental_load_electric..J | Total heating output energy from electric supplemental coil (J)       |
|           | stat.dx_heating_defrost_energy..kBtu                | Total heat pump electricity energy for defrost (kBtu)                 |
|           | stat.dx_heating_ratio_defrost                       | Ratio of heat pump defrost electricity to heat pump heating energy    |
|           | stat.hours_below_XXF..hr                            | Number of hours below given outdoor air temperature during simulation |

