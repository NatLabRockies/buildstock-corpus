<!-- comstock comstock_amy2018_2026_release_1 | upgrade_measures | measure_pdfs/95014.pdf | status: osti_pdf | source_url: https://docs.nlr.gov/docs/fy25osti/95014.pdf | publication_url: https://docs.nlr.gov/docs/fy25osti/95014.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: upgrade_measures/measure_pdfs/95014.md | section: Executive Summary | lines: 164-220 -->
## Executive Summary

Building on the 3-year effort to calibrate and validate the U.S. Department of Energy's ResStock™ and ComStock™ models, this work produces national datasets that empower analysts working for federal, state, utility, city, and manufacturer stakeholders to answer a broad range of questions regarding their commercial building stock.

ComStock is a highly granular, bottom-up model that uses multiple data sources, statistical sampling methods, and advanced building energy simulations to estimate the annual subhourly energy consumption of the commercial building stock across the United States. The baseline model intends to represent the U.S. commercial building stock as it existed in 2018. The methodology and results of the baseline model are discussed in the final technical report of the End-Use Load Profiles project.

The goal of this work is to develop energy efficiency and demand flexibility end-use load shapes that cover high-impact, market-ready (or nearly market-ready) measures. 'Measures' refer to various 'what-if' scenarios that can be applied to buildings.

An end-use savings shape is the difference in energy consumption between a baseline building (or collection of buildings) and a building with an energy efficiency or demand flexibility measure applied. It results in a time-series profile broken down by end use and fuel (electricity or on-site gas, propane, or fuel oil use) at each time step, as well as annual aggregations.

This report describes the modeling methodology for a single end-use savings shape measure-Condensing Gas Boilers-and briefly introduces key results. The full public dataset can be accessed on the ComStock Data Lake or via the Data Viewer at comstock.nrel.gov. The public dataset enables users to create custom aggregations of results for their use case (e.g., filter to a specific county).

Key modeling assumptions and technology details are summarized in Table ES-1. National annual results for site energy, utility bills, and carbon emissions equivalent (CO2e) are summarized in Table ES-2, Table ES-3, and Table ES-4.

Table ES-1. Summary of Key Modeling Specifications

| Measure Scenario Overview   | This measure scenario replaces existing gas boilers with higher-efficiency condensing gas boilers. Condensing gas boilers offer a more efficient alternative to traditional gas boilers because they recover exhaust heat through a secondary heat exchanger. The water vapor that normally exits through the flue in a traditional boiler is instead condensed into water droplets, and the excess heat is extracted and used to create heating energy.                                                                                                    |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Performance Assumptions     | This measure assumes a nominal thermal efficiency of 0.95 (95%), whereas existing noncondensing boilers are typically closer to 80% efficiency. In this modeling, we use performance curves for efficiency as a function of return water temperature and part load ratio from the Lochinvar Crest Condensing Boiler. However, these performance curves are similar among products and are meant to represent the general technology rather than a single product offering. This measure is considered a minimal boiler upgrade, in which only the boiler is |
| Applicability               | This measure is applicable to buildings served by hot water boiler systems, which represent 26% of the baseline stock floor area. It is not applicable to buildings served by district heating hot water.                                                                                                                                                                                                                                                                                                                                                   |
| Release                     | 2025 Release 1: 2025/comstock_amy2018_release_1/                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

Table ES-2. Key Results for Annual Site Energy Savings

| Fuel Type   |   Absolute Savings (TBtu) |   Baseline Total, All Buildings (TBtu) | Percent Savings, All Buildings (%)   |   Baseline Total, Applicable Buildings Only (TBtu) | Percent Savings, Applicable Buildings Only (%)   |
|-------------|---------------------------|----------------------------------------|--------------------------------------|----------------------------------------------------|--------------------------------------------------|
| Natural Gas |                      84.8 |                                 1524.1 | 5.6%                                 |                                              670.4 | 12.6%                                            |
| Electricity |                      -2.5 |                                 3173.4 | -0.1%                                |                                              754.5 | -0.3%                                            |
| Other Fuel* |                       1.0 |                                   53.7 | 1.9%                                 |                                                6.7 | 15.4%                                            |
| Total       |                      83.4 |                                 4751.2 | 1.8%                                 |                                             1431.7 | 5.8%                                             |

*Combination of fuel oil and propane annual site energy results. TBtu = trillion British thermal units.

Table ES-3. Key Results for Annual Bill Savings

| Fuel Type   |   Absolute Savings (Billion U.S Dollars, 2022) |   Baseline Total, All Buildings (Billion U.S Dollars, 2022) | Percent Savings, All Buildings (%)   |   Baseline Total, Applicable Buildings Only (Billion U.S Dollars, 2022) | Percent Savings, Applicable Buildings Only (%)   |
|-------------|------------------------------------------------|-------------------------------------------------------------|--------------------------------------|-------------------------------------------------------------------------|--------------------------------------------------|
| Natural Gas |                                            1.0 |                                                        17.4 | 5.5%                                 |                                                                     7.7 | 12.4%                                            |
| Electricity |                                           -0.1 |                                                       107.7 | -0.1%                                |                                                                    26.0 | -0.3%                                            |
| Fuel Oil    |                                            0.0 |                                                         0.7 | 5.2%                                 |                                                                     0.2 | 15.4%                                            |
| Propane     |                                            0.0 |                                                         1.0 | 0.0%                                 |                                                                     0.0 | 0.0%                                             |
| Total       |                                            0.9 |                                                       126.8 | 0.7%                                 |                                                                    34.0 | 2.7%                                             |

Electricity bill savings in this table are calculated using the mean electricity rate available for each building. Other electricity rate structures are available in this report and in the public dataset.

Table ES-4. Key Results for Annual CO2e Savings

| Fuel Type   |   Absolute Savings (MMT CO 2 e) |   Baseline Total, All Buildings (MMT CO 2 e) | Percent Savings, All Buildings (%)   |   Baseline Total, Applicable Buildings Only (MMT CO 2 e) | Percent Savings, Applicable Buildings Only (%)   |
|-------------|---------------------------------|----------------------------------------------|--------------------------------------|----------------------------------------------------------|--------------------------------------------------|
| Natural Gas |                             5.7 |                                        101.8 | 5.6%                                 |                                                     44.8 | 12.6%                                            |
| Electricity |                            -0.2 |                                        239.6 | -0.1%                                |                                                     53.4 | -0.3%                                            |
| Fuel Oil    |                             0.1 |                                          1.7 | 5.2%                                 |                                                      0.6 | 15.4%                                            |
| Propane     |                             0.0 |                                          2.7 | 0.0%                                 |                                                      0.0 | 0.0%                                             |
| Total       |                             5.6 |                                        345.9 | 1.6%                                 |                                                     98.8 | 5.6%                                             |

Electricity emissions avoided in this table are calculated using the Cambium Long-Run Marginal Emissions Rate (LRMER) High Renewable Energy Cost 15-Year grid scenario. Other grid scenarios are presented in this report and in the public dataset. MMT CO2e = million metric tons carbon dioxide equivalent.

