<!-- comstock comstock_amy2018_2026_release_1 | upgrade_measures | assets/files/ComStock Measure Doc_Lighting Control for Emission Reduction.pdf | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/assets/files/ComStock%20Measure%20Doc_Lighting%20Control%20for%20Emission%20Reduction.pdf | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/ComStock%20Measure%20Doc_Lighting%20Control%20for%20Emission%20Reduction.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: upgrade_measures/unpublished_docs/upgrade_measures/ComStock Measure Doc_Lighting Control for Emission Reduction.md | section: 3.4  Utility Bills | lines: 296-330 -->
## 3.4  Utility Bills

ComStock provides utility bill estimates for several fuel types in buildings: electricity, natural gas, propane, and fuel oil. The current implementation represents utility bills circa 2022, which is the most current year of utility data available from the U.S. Energy Information Administration (EIA). This section provides a high-level overview of the methodology behind utility bills in ComStock, but more detailed information is available in the ComStock Reference Documentation [30]. Summary statistics from this implementation are shown in Table. Note that ComStock does not currently estimate utility bills for district heating and cooling.

Table 4. Summary Statistics of Utility Bill Implementation in ComStock by Fuel Type

| Fuel Type   | Minimum Price ($)   | Average Price ($)   | Maximum Price ($)   |
|-------------|---------------------|---------------------|---------------------|
| Natural gas | $0.070/kBtu         | $0.012/kBtu         | $0.048/kBtu         |
| Propane     | $0.022/kBtu         | $0.032/kBtu         | $0.052/kBtu         |
| Fuel oil    | $0.027/kBtu         | $0.033/kBtu         | $0.036/kBtu         |
| Electricity | $0.003/kBtu         | $0.035/kBtu         | $3.530/kBtu         |

Natural gas bills are estimated using 2022 EIA averages by state. 2022 EIA natural gas prices (commercial price) and EIA heat content of natural gas delivered to consumers are used to create an energy price in dollars per thousand Btu [38].

Propane and fuel oil bills are estimated using 2022 EIA averages by state. Residential No. 2 distillate prices by sales type, EIA residential weekly heating oil and propane prices (October -March), and EIA assumed heat content for these fuels are used to create an energy price in dollars per thousand Btu [39]. Residential prices are used because commercial prices are only available at the national resolution. Additionally, most commercial buildings using these fuels are assumed to be smaller buildings in which a residential rate is likely realistic. For states where state-level pricing was available, these prices are used directly. For other states, Petroleum Administration for Defense District (PADD) average pricing is used. For states where PADD-level pricing is not available, national average pricing is used.

The primary resource for ComStock electric utility rates is the Utility Rate Database (URDB), which includes rate structures for about 85% of the buildings and 85% of the floor area in ComStock [40]. The URDB rates include detailed cost features such as time-of-use pricing, demand charges, and ratches. ComStock only uses URDB rates that were entered starting in 2013, and a cost adjustment factor is applied such that the rates reflect 2022 U.S. dollars.

Table 3. On-Site Fossil Fuel Emissions Factors

| Fuel        | Emissions Factor                |
|-------------|---------------------------------|
| Natural gas | 147.3 lb/MMBtu (228.0 kg/MWh) a |
| Propane     | 177.8 lb/MMBtu (182.3 kg/MWh)   |
| Fuel oil    | 195.9 lb/MMBtu (303.2 kg/MWh)   |

a MMBtu = million British thermal units

URDB rates are assigned to ComStock models at the census tract level. The URDB can include several rate structures for a census tract. Instead of attempting to presume any single rate, multiple rates from the model's census tract are simulated; the ComStoc k dataset includes the minimum, median, mean, and maximum simulated rates for each model.

Many precautions are implemented to prevent less reasonable rates from being applied. This includes removing noncommercial rates, rates with non-building-load keywords (e.g., security light, irrigation, snow, cotton gin), rates where the load profile does not follow any potential minimum/maximum demand or energy consumption qualifiers, and rates that cause suspiciously low (&lt;$0.01/kWh) or high (&gt;$0.45/kWh) blended averages. Additionally, any bill that is lower than 25% of the median or higher than 200% of the median is eliminated to avoid extreme bills.

For buildings with no URDB electric utility assigned, or for buildings where none of the stored rates are applicable, the annual bill is estimated using the 2022 EIA Form 861 average prices based on the state each model is located in [41]. While this method does not reflect the detailed rate structures and demand charges, it is a fallback for the 15% of buildings in ComStock with no utility assigned.

