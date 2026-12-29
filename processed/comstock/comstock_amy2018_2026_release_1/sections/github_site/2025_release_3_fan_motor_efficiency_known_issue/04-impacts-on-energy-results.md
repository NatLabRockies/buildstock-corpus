<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/2025_release_3_fan_motor_efficiency_known_issue.md | section: Impacts on Energy Results | lines: 17-64 -->
## Impacts on Energy Results
Because fan motor heat is added to the air the fan delivers, the extra fan electricity also added to cooling loads and offset heating loads. In affected buildings, ComStock 2025 Release 3 therefore overestimates fan electricity and cooling energy and underestimates heating energy. Table 1 summarizes the national impact estimated from internal testing, which compared ComStock simulations with and without the fix.

*Table 1. Estimated change in U.S. commercial building annual energy when the issue is corrected*

| **Fuel and end use**         | **Change when corrected (TBtu)** | **Change when corrected (%)** |
|------------------------------|----------------------------------|-------------------------------|
| Fan electricity              | −139.5                           | −18.2%                        |
| Cooling electricity          | −29.2                            | −3.5%                         |
| Heating electricity          | +7.6                             | +2.5%                         |
| Natural gas heating          | +29.0                            | +2.6%                         |
| Propane and fuel oil heating | +3.3                             | +2.0% to +3.6%                |
| **Total electricity**        | **−161.5**                       | **−4.3%**                     |
| **Total natural gas**        | **+29.0**                        | **+1.3%**                     |
| **Total site energy**        | **−129.2**                       | **−2.0%**                     |

*These estimates come from internal test simulations that use a newer building sample than 2025 Release 3. They show the direction and approximate size of the error in 2025 Release 3, not exact corrections to its values.*

The impact is concentrated in building types where PSZ systems on older HVAC templates are common (Table 2). When corrected, fan electricity in small offices decreases by about 40% and total site energy by about 8%. Warehouses, restaurants, outpatient buildings, small hotels, and strip malls also see fan electricity decrease by more than 20%. Large offices, hospitals, and large hotels, which are mostly served by central variable air volume systems or PTACs, change by less than 3% in fan electricity.

*Table 2. Estimated change in annual energy by building type when the issue is corrected (cooling and heating include all fuels)*

| **Building type**        | **Fan electricity** | **Cooling** | **Heating** | **Total site energy** |
|--------------------------|---------------------|-------------|-------------|-----------------------|
| Small office             | −39.7%              | −11.1%      | +9.8%       | −7.9%                 |
| Warehouse                | −29.9%              | −5.8%       | +1.9%       | −2.3%                 |
| Full service restaurant  | −29.1%              | −8.7%       | +4.7%       | −3.2%                 |
| Quick service restaurant | −28.7%              | −8.8%       | +9.7%       | −3.1%                 |
| Outpatient               | −26.2%              | −4.6%       | +4.2%       | −3.3%                 |
| Small hotel              | −23.5%              | −2.0%       | +5.4%       | −1.7%                 |
| Retail strip mall        | −22.3%              | −5.9%       | +5.7%       | −3.7%                 |
| Grocery                  | −14.9%              | −5.6%       | +1.8%       | −1.1%                 |
| Medium office            | −14.0%              | −2.1%       | +2.1%       | −1.9%                 |
| Retail standalone        | −13.2%              | −3.2%       | +4.1%       | −2.7%                 |
| Secondary school         | −10.8%              | −1.6%       | +1.4%       | −0.9%                 |
| Primary school           | −4.9%               | −0.7%       | +0.8%       | −0.5%                 |
| Large hotel              | −2.8%               | −0.2%       | +0.3%       | −0.1%                 |
| Large office             | −0.5%               | −0.1%       | +0.1%       | −0.1%                 |
| Hospital                 | −0.2%               | 0.0%        | 0.0%        | 0.0%                  |

*Source: internal test simulations, as in Table 1.*

This issue is a major contributor to ComStock fan electricity being higher than estimates from the 2018 Commercial Buildings Energy Consumption Survey (CBECS). In internal testing, national fan electricity was about 48% above the CBECS estimate with the issue and about 21% above it after the fix (Figure 1). Note that the fan energy presented in CBECS is a disaggregated estimate rather than directly measured data.

![](../../../assets/images/2025_release_3_fan_motor_efficiency_fig1.png)

*Figure 1. Annual fan electricity by building type from internal testing: CBECS 2018 with its 95% confidence interval, ComStock with the issue (Before), and ComStock with the fix (After)*

