<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md | section: Affected Files and Upgrade Results | lines: 65-105 -->
## Affected Files and Upgrade Results
All ComStock 2025 Release 3 data products that report energy for affected buildings carry this issue, including the metadata and annual results files and the timeseries files on the Open Energy Data Initiative (OEDI) data lake, and the Data Viewer. The most affected fields are:
- Fan electricity (fields beginning with `out.electricity.fans`)
- Cooling and heating energy for all fuels
- Electricity, natural gas, and site energy totals and energy use intensities (EUIs), along with the utility bills and emissions calculated from them

The issue has a larger effect on the files for upgrade measures that replace packaged RTUs or their supply fans, such as the heat pump RTU, advanced RTU, advanced RTU controls, and ground source heat pump upgrades, and the packages that include them (complete list shown in Table 3). These upgrades assign their own efficiency to the new fans, so their upgrade results are less affected, but the baseline they are compared against uses too much fan energy. As a result, fan energy savings and total energy savings for these upgrades in 2025 Release 3 are likely overstated, in some cases substantially. In internal testing, correcting the issue lowered baseline fan electricity by about 25% in the buildings where the heat pump RTU upgrades apply. The DOAS with mini-split heat pump upgrade keeps the building’s existing supply fan, so its upgrade results carry the same issue as the baseline.

*Table 3. Most-affected 2025 ComStock Release 3 upgrades*

| **Measure ID** | **Upgrade name**                                                                    |
|----------------|-------------------------------------------------------------------------------------|
| hvac_0001      | HP Boiler, Electric Backup                                                          |
| hvac_0002      | HP Boiler, Gas Backup                                                               |
| hvac_0003      | DOAS HP Minisplits                                                                  |
| hvac_0004      | Variable Speed HP RTU, Original Heating Fuel Backup                                 |
| hvac_0005      | Variable Speed HP RTU, Electric Backup                                              |
| hvac_0006      | VRF with DOAS                                                                       |
| hvac_0010      | VRF with 25pct Upsizing Allowance                                                   |
| hvac_0011      | Standard Performance HP RTU, Electric Backup + New Windows                          |
| hvac_0012      | Unoccupied AHU Control                                                              |
| hvac_0013      | Variable Speed HP RTU, Electric Backup, Energy Recovery                             |
| hvac_0014      | Advanced RTU Controls                                                               |
| hvac_0015      | Hydronic Water-to-Water Geothermal Heat Pump                                        |
| hvac_0016      | Packaged Water-to-Air Geothermal Heat Pump                                          |
| hvac_0017      | Console Water-to-Air Geothermal Heat Pump                                           |
| hvac_0018      | Standard Performance HP RTU, Electric Backup                                        |
| hvac_0019      | Standard Performance HP RTU, Electric Backup + Roof Insulation                      |
| hvac_0020      | Standard Performance HP RTU, Electric Backup, 32F Lockout                           |
| hvac_0021      | Commercial HVAC Challenge HP RTU, Electric Backup, -10F Lockout                     |
| hvac_0023      | Standard Performance HP RTU, Electric Backup, 2F Unoccupied Htg Thermostat Setback  |
| hvac_0025      | Standard Performance HP RTU using Lab Data, Electric Backup                         |
| hvac_0028      | Advanced RTU                                                                        |
| pkg_0002       | Package 2, LED Lighting + Variable Speed HP RTU or HP Boilers                       |
| pkg_0003       | Package 3, Package 1 + Package 2                                                    |
| pkg_0004       | Package 4, Package 2 with Standard Performance HP RTU                               |
| pkg_0005       | Package 5, Variable Speed HP RTU or HP Boilers + Economizer + DCV + Energy Recovery |
| pkg_0006       | Package 6, Hydronic GHP or Packaged GHP or Console GHP                              |
| pkg_0010       | Package 10, Package 1 + Package 6                                                   |
| pkg_0011       | Package 11, Package 10 + LED Lighting                                               |

