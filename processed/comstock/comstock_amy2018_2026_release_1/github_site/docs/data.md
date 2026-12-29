<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/data.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/data.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/data.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Data

Given the complexity of the ComStock software workflow, and the big-data skill set and computing hardware required, the pathway for professionals and researchers to use ComStock successfully is to interact with the pre-created results, rather than running the ComStock modeling tool. This section provides information about accessing ComStock data, and a list of published datasets.

[Data Access Platforms, Structure and Contents](#data-access-platforms-structure-and-contents)

## Published Datasets
These datasets describe the timeseries energy consumption of the U.S. commercial building stock at the end-use level. For details on how it was created and validated, please see the project’s [final report](https://www.nlr.gov/buildings/end-use-load-profiles.html). See the [Data Access Platforms, Structure and Contents](#data-access-platforms-structure-and-contents) section for more details about the data.

Each dataset release is introduced with a webinar presentation. Access the webinar recordings and slides on the [Upgrade Measures](docs/upgrade_measures/upgrade_measures.md) page.

ComStock dataset releases are summarized in the following table with links for accessing the aggregate results.

**<span style="color:red">DATASET NOTICES</span>**
- In **ComStock 2026 Release 1**, humidification electricity is included in electricity totals but has no end-use column, so the electricity end uses sum to less than total electricity in about 1,800 large office models. See the [known issue documentation](docs/resources/explanations/humidification_electricity_known_issue.md) for more information.
- In **ComStock 2026 Release 1**, school heating and cooling setpoint schedules do not follow the school calendar, which likely overstates school heating and cooling energy. See the [known issue documentation](docs/resources/explanations/school_setpoint_schedules_known_issue.md) for more information.
- In **ComStock 2026 Release 1**, `in.cluster_id` and `in.cluster_name` differ from the published cluster definition in 100 counties. No energy results are affected. See the [known issue documentation](docs/resources/explanations/cluster_definition_mismatch_known_issue.md) for more information.
- In **ComStock 2025 Release 1 thru 2026 Release 1**, the applicability columns of some measures in upgrade packages pkg_0008 (Package 8), pkg_0010 (Package 10), and pkg_0011 (Package 11) are false for every building, even though the results include those measures. Energy results are not affected. See the [known issue documentation](docs/resources/explanations/package_applicability_columns_known_issue.md) for more information.
- In **ComStock 2024 Release 1 thru 2026 Release 1**, electricity bill results are too low for commercial buildings in retail choice states. See the [known issue documentation](docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.md) for more information.

|      | **ComStock Standard Dataset Release<br>2026 Release 1 - 2018 Weather** | **ComStock Standard Dataset Release<br>2025 Release 3 - 2018 Weather** | **ComStock Standard Dataset Release<br>2025 Release 2 - 2012 Weather** | **ComStock Standard Dataset Release<br>2025 Release 2 - 2018 Weather** | **ComStock Standard Dataset Release<br>2025 Release 1 - 2018 Weather** |  **ComStock Standard Dataset Release<br>2024 Release 2 - 2018 Weather**  |  **ComStock End Use Savings Shape 2024 Release 1 - 2018 Weather**  |**ComStock End Use Savings Shape 2023 Release 2 - 2018 Weather** |   **ComStock End Use Savings Shape 2023 Release 1 - 2018 Weather**   |   **ComStock End Use Load Profiles - 2018 Weather**   |   **ComStock End Use Load Profiles - Typical Weather**   |
|   **OEDI Name**   | 2026/comstock_amy2018_release_1 | 2025/comstock_amy2018_release_3 | 2025/comstock_amy2012_release_2 | 2025/comstock_amy2018_release_2 | 2025/comstock_amy2018_release_1 | 2024/comstock_amy2018_release_2 | 2024/comstock_amy2018_release_1   |   2023/comstock_amy2018_release_2   |   2023/comstock_amy2018_release_1   |   2021/comstock_amy2018_release_1   |   2021/comstock_tmy3_release_1   |
|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
|	**Data Viewer**	| [by_state](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2026_ts_by_state_vu)<br>[by_puma_northeast](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2026_ts_by_state_ne_vu)<br>[by_puma_midwest](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2026_ts_by_state_midwest_vu)<br>[by_puma_south](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2026_ts_by_state_south_vu)<br>[by_puma_west](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2026_ts_by_state_west_vu) | [by_state](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r3_2025_ts_by_state_vu)<br>[by_puma_northeast](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r3_2025_ts_by_state_ne_vu)<br>[by_puma_midwest](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r3_2025_ts_by_state_midwest_vu)<br>[by_puma_south](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r3_2025_ts_by_state_south_vu)<br>[by_puma_west](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r3_2025_ts_by_state_west_vu) |[by_state](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2012_r2_2025_ts_by_state_vu)<br>[by_puma_northeast](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2012_r2_2025_ts_by_state_ne_vu)<br>[by_puma_midwest](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2012_r2_2025_ts_by_state_midwest_vu)<br>[by_puma_south](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2012_r2_2025_ts_by_state_south_vu)<br>[by_puma_west](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2012_r2_2025_ts_by_state_west_vu) | [by_state](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2025_ts_by_state_vu)<br>[by_puma_northeast](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2025_ts_by_state_ne_vu)<br>[by_puma_midwest](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2025_ts_by_state_midwest_vu)<br>[by_puma_south](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2025_ts_by_state_south_vu)<br>[by_puma_west](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2025_ts_by_state_west_vu) | *Not available for this release* | [by_state](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2024_ts_by_state_vu)<br>[by_puma_northeast](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2024_ts_by_state_vu_northeast)<br>[by_puma_midwest](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2024_ts_by_state_vu_midwest)<br>[by_puma_south](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2024_ts_by_state_vu_south)<br>[by_puma_west](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2024_ts_by_state_vu_west) | [by_state]( https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2024_by_state_vu)<br>Unavailable: by_puma_northeast<br>Unavailable: by_puma_midwest<br>Unavailable: by_puma_south<br>Unavailable: by_puma_west	| [by_state]( https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r2_2023_by_state_vu)|	[by_state](https://comstock.nlr.gov/dataviewer/?datasetName=vizstock_comstock_amy2018_r1_2023_by_state_vu) |	[by_state](https://comstock.nlr.gov/dataviewer?datasetName=vizstock_comstock_amy2018_release_1_by_state_vu)<br>Unavailable: by_puma_northeast<br>Unavailable: by_puma_midwest<br>Unavailable: by_puma_south<br>Unavailable: by_puma_west	|	[by_state](https://comstock.nlr.gov/dataviewer?datasetName=vizstock_comstock_tmy3_release_1_by_state_vu)<br>Unavailable: by_puma_northeast<br>Unavailable: by_puma_midwest<br>Unavailable: by_puma_south<br>Unavailable: by_puma_west |
|	**OEDI Data Lake**	| [OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2F) | [OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2018_release_3%2F) | [OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2012_release_2%2F) | [OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2018_release_2%2F)|[OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2018_release_1%2F)| [OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2024%2Fcomstock_amy2018_release_2%2F) | [OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2024%2Fcomstock_amy2018_release_1%2F) |	[OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2023%2Fcomstock_amy2018_release_2%2F)	|	[OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2023%2Fcomstock_amy2018_release_1%2F)	|	[OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2021%2Fcomstock_amy2018_release_1%2F)	|	[OEDI Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2021%2Fcomstock_tmy3_release_1%2F)	|
|	**Publication Date**	| Dec. 2026 | Nov. 2025|  Nov. 2025 | August 2025 | June 2025| Dec. 2024  | March 2024  |   Sept. 2023 |   March 2023  |	Oct. 2021	|	Oct. 2021	|
|	**Release #**	| 2026_1 | 2025_3  | 2025_2  | 2025_2 | 2025_1 | 2024_2  | 2024_1	|2023_2  |	2023_1	|	2021_1	|	2021_1	|
|	**Building Stock<br>Represented**	| U.S. commercial sector circa 2018 | U.S. commercial sector circa 2018 | U.S. commercial sector circa 2018 | U.S. commercial sector circa 2018 |	U.S. commercial sector circa 2018 |	U.S. commercial sector circa 2018 |	U.S. commercial sector circa 2018	|	U.S. commercial sector circa 2018	|	U.S. commercial sector circa 2018	|	U.S. commercial sector circa 2018	|	U.S. commercial sector circa 2018	|
|	**Upgrades Available<sup>*</sup>**	| 69 | 65 | 61 | 61 | 57 | 39 | 30 |	17	|	9	|	None	|	None  |
|	**Weather Year**	| [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2Fweather%2F) | [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2018_release_3%2Fweather%2F)| [amy2012](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2012_release_2%2Fweather%2F)| [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2018_release_2%2Fweather%2F)| [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2025%2Fcomstock_amy2018_release_1%2Fweather%2F) | [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2024%2Fcomstock_amy2018_release_2%2Fweather%2F) | [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2024%2Fcomstock_amy2018_release_1%2Fweather%2F) |   [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2023%2Fcomstock_amy2018_release_2%2Fweather%2F)	|   [amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2023%2Fcomstock_amy2018_release_1%2Fweather%2F)	|	[amy2018](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2021%2Fcomstock_amy2018_release_1%2Fweather%2F)	|	[tmy3](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2021%2Fcomstock_tmy3_release_1%2Fweather%2F)	|

*Visit the [Upgrade Measures](docs/upgrade_measures/upgrade_measures.md) page for list of available upgrade measures and measure documentation.

## Data Access Platforms, Structure and Contents
At the most fundamental level, the ComStock dataset is a collection of end-use load profiles of approximately 350,000 building energy models. The output of each building energy model is 1 year of energy consumption in 15-minute intervals, separated into end-use categories.

Accessing national ComStock building load profiles in the full dataset requires big-data skills that make the full dataset inaccessible for most users. To support many use cases, aggregate load profiles for the following geographic resolutions are published for ComStock releases:

- 16 ASHRAE/International Energy Conservation Code climate zones
- 5 U.S. Department of Energy Building America climate zones
- 8 Electric System independent system operator and regional transmission organization regions
- 2,400+ U.S. Census Public Use Microdata Areas
- 3,000+ U.S. counties.

### Data Access Platforms
The following table summarizes the various ways to access and use ComStock data.
![](../assets/images/data_access_summary.PNG)

The dataset has been formatted to be accessible in four main ways to meet the needs of many different users and use cases.

<img src="..\assets\images\metadata_icon.png" style="height:25px;"/>  **Metadata**: Files of individual model characteristics together with annual results, commonly referred to as the “metadata” file

<img src="..\assets\images\load_profile_icon.png" style="height:25px;"/>  **Load Profiles**: Timeseries load profiles (individual building and pre-aggregated) in downloadable spreadsheets

<img src="..\assets\images\web_data_viewer_icon.png" style="height:25px;"/>   **Data Viewer**: A web-based data viewer, customizable time scales and aggregations

<img src="..\assets\images\database_icon.png" style="height:25px;"/>  **Full Database**: A detailed format that can be queried with big data tools

Aggregate ComStock datasets can be accessed via the [Open Energy Data Initiative (OEDI) Data Lake](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2F) and the [ComStock data viewer](https://comstock.nlr.gov/). ComStock datasets are published with actual weather data (AMY). In the initial public dataset release (2021_1), there are two versions published: one with AMY weather, and another with typical weather data (TMY3). Note that the TMY3 15-minute energy data should not be used for larger geographies because weather events are not regionally aligned.

For information on how to query the full ComStock dataset, please refer to this [documentation](https://github.com/openEDI/documentation/blob/main/NREL_Building_Stock/Query_ComStock_Athena.md). Please note that the documentation was published nearly five years ago and has not been maintained. While it still contains helpful guidance for querying ComStock results on Athena, it does not reflect the current list of column names or modeled upgrades. For the most up-to-date information, refer to the `data_dictionary.tsv` for available columns and the `upgrades_lookup.json` for upgrade IDs associated with a specific dataset release—both available on OEDI.

Please note, there are separate public datasets available for residential and commercial building stocks.

### ComStock Data Viewer
The ComStock data viewer exists to quickly filter, slice, combine, visualize, and download the results in custom ways. This platform is available at [comstock.nlr.gov](https://comstock.nlr.gov). Multiple geographic views of the datasets on the data viewer have been created: by state, and by Census region by PUMA.

![](../assets/images/data_viewer_screenshot.PNG)

### Open Energy Data Initiative (OEDI) Data Lake
OEDI is an energy information portal, and is developed and maintained by the National Laboratory of the Rockies with funding and support from the U.S. Department of Energy and a network of International Partners & Sponsors. The OEDI data lake contains comprehensive aggregate data for ComStock releases. This includes metadata and timeseries energy consumption results (baseline and upgrades, if applicable), individual building energy models, weather files, geographic information, and data dictionaries.

The ComStock release directory structure of the data lake is summarized in the table, below. For more detailed information about the contents of the ComStock OEDI data lake, visit the [README](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md).

#### OEDI Directory Structure and Contents[^1]

| **Name**                              | **Contents**|
|---------------------------------------|-------------|
|building_energy_models                 | Building energy models, in [OpenStudio](https://www.openstudio.net/) format, that were run to create the dataset.|
|commercial_gap_model                   | Estimates the county-level, hourly electricity consumption of Commercial-sector (building and non-building, e.g. street lighting) uses not modeled in ComStock – the “commercial gap”.|
|comparison_plots                       | Plots comparing this ComStock release to CBECS 2018, including energy consumption, and energy use intensity by fuel type, building type, vintage, and census division, and floor area by building type, vintage, and census division. Starting with 2026 Release 1, this folder holds an interactive [comparison dashboard](docs/resources/explanations/comparison_dashboard.md) that compares annual results with CBECS 2018 and electricity timeseries results with AMI data in several regions, together with the data behind its figures.|
|geographic_information                 | Information on various geographies used in the dataset provided for convenience. Includes map files showing the shapes of the geographies (states, PUMAs) used for partitioning and a lookup table mapping between census tracts and various other geographies. |
|metadata_and_annual_results            | Building characteristics (age, area, HVAC system type, etc.) and annual results for each building energy models.|
|metadata_and_annual_results_aggregates | Building characteristics (age, area, HVAC system type, etc.) and annual results aggregated to a specific geography (e.g, state, county, PUMA).|
|timeseries_aggregates                  | Aggregate end-use load profiles by building type and geography that can be opened and analyzed in Excel, python, or other common data analysis tools.|
|timeseries_individual_buildings        | The raw individual building timeseries data. The file names in this directory correspond to the “bldg_id” column in the metadata_and_annual_results and metadata_and_annual_results_aggregates files.|
|weather                                | Key weather data used as an input to run the building energy models to create the dataset.|
|data_dictionary.tsv                    | Describes the column names found in the metadata and timeseries data files. This file also specifies which columns are included in the “basic” and “full” metadata files.|
|enumeration_dictionary.tsv             | Expands the definitions of the enumerations used in the metadata files.|
|upgrades_lookup.json                   | Lookup table with upgrade ID and upgrade name for the given dataset release. Upgrade ID 0 is always the baseline: the existing building stock with no upgrade applied. |
|measure_name_crosswalk.csv             | Relates a universal “Measure ID” and the upgrade IDs and upgrade names (found in upgrades_lookup.json) across dataset releases.|

#### File Types and How to Open
The following table lists the file types included on the ComStock OEDI data lake and provides details for how to open each file type.

|     File type                             |     Description                                                                                                                                                                                                                  |     How to Open                                                                                                                                                                        |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     .csv (Comma-Separated Values)         |     A plain text file that stores tabular data, where   each line is a data row and values are separated by commas.                                                                                                              |     Use spreadsheet software like Excel or Google   Sheets, or programmatically with tools like Python’s “pandas.”                                                                     |
|     .json (JavaScript Object Notation)    |     A lightweight, text-based format for storing   structured data as key-value pairs; widely used in APIs and configurations.                                                                                                   |     Open with any text editor or view/edit with code   editors like VisualStudioCode; programmatically accessible with Python (json   module) or JavaScript.                           |
|     .osm (OpenStudio Model)               |     A file format used by OpenStudio to define energy   models for buildings, including geometry, HVAC, schedules, and loads.                                                                                                    |     Open with the OpenStudio   Application or edit programmatically with the OpenStudio   SDK.     Note that OpenStudio files can be converted to   EnergyPlus IDF files as needed.    |
|     .parquet                              |     A columnar storage file format optimized for   large-scale data processing, commonly used with big data tools. The file   sizes are much smaller than the .csv versions and are therefore easier to   download and store.    |     Use Python libraries like “pyarrow” or “pandas”, or   tools like Apache Spark.                                                                                                     |
|     .tsv (Tab-Separated Values)           |     Similar to CSV, but uses tabs instead of commas to   separate values; used for cleanly formatted tabular data.                                                                                                               |     Open with Excel, Google Sheets (specifying tab as   delimiter), or programmatically using tools such as Python.                                                                    |

### Dataset Naming Convention
ComStock releases on OEDI and the data viewer use the following naming convention.
```
         <dataset type>_<weather data>_<year of publication>_release_<release number>
 example:   comstock   _   amy2018    _         2021        _release_       1
  result:   comstock_amy2018_2021_release_1
```
  - dataset type
    - resstock = residential buildings stock
    - comstock = commercial building stock
  - weather data
    - amy2018 = actual meteorological year 2018 (2018 weather data from NOAA ISD, NSRDB, and MesoWest)
    - tmy3 = typical weather from 1991-2005 (see [this publication](https://www.nlr.gov/docs/fy08osti/43156.pdf) for details)
  - year of publication
    - 2021 = dataset was published in 2021
    - 2022 = dataset was published in 2022
    - etc.
  - release
    - release_1 = first release of the dataset during the year of publication
    - release_2 = second release of the dataset during the year of publication
    - etc.

### Field Naming Convention

The field naming convention is fairly simple. At the highest level there is – “in.” for inputs, “out.” for outputs, “calc.” for calculated fields, then a handful of columns that provide simulation information.

For the "out." prefix there is a second level that includes – fuel type, emissions, utility bills, model parameter and statistic fields, and total site energy. The "in." prefix does not have a second level.

The third level of “out.” is where you’ll find the energy consumption for the end uses.

Finally, units are denoted by a “..” with the unit following.

| Level | Prefix or Name | Description | Example |
|-------|----------------|-------------|---------|
| First level | `in.` | Inputs of building characteristics and geospatial codes | `in.window_type` |
| First level | `out.` | Simulation outputs | `out.electricity.refrigeration.energy_consumption..kwh` |
| First level | `calc.` | Calculated values such as totals and % savings | `calc.weighted.electricity.cooling.energy_consumption..tbtu` |
| First level | `weight` | Value for scaling single model results to national scale | `4.8960474` |
| First level | `bldg_id` | Unique ID of the building model | `3324` |
| First level | `upgrade` | Unique ID number for upgrade | `5` |
| First level | `model_count` | Number of models aggregated (timeseries files) | `5334` |
| First level | `applicability` | Whether the upgrade was applied to the model | `FALSE` |
| Second level | `out.[fuel type]` | Fuel type - electricity, natural gas, etc. | `out.natural_gas.water_systems.energy_consumption..kwh` |
| Second level | `out.emissions` | Emission values | `out.emissions.electricity.egrid..co2e_kg` |
| Second level | `out.utility_bills` | Utility bill values | `out.utility_bills.electricity_bill_intensity..usd_per_ft2` |
| Second level | `out.params` | Model parameters and summary statistics | `out.params.dx_cooling_average_cop..cop` |
| Second level | `out.qoi` | Quantities of interest such as peak demand | `out.qoi.maximum_daily_use_summer_kw..kw` |
| Second level | `out.site_energy` | Total of all end uses, site energy | `out.site_energy.total.energy_consumption..kwh` |
| Third level | `out.[fuel type].[end use]` | End uses – heating, cooling, lighting, water systems, etc. | `out.electricity.heating.energy_consumption..kwh` |
| Units | `..foo` | `..` denotes the start of the unit name | `..kWh_per_ft2` |

[^1]: OEDI file structure for 2024 Release 2 and continuing forward
