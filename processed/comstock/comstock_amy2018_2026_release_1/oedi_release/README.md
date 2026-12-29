<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md?versionId=oLSaufCSAqtxpODUUXBzboJ7t6b58Bs5 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# README: ComStock 2026 Release 1

Published 12/22/2026

## Introduction

This README provides key information to help users navigate and understand the ComStock dataset. The commercial building sector stock model, or ComStock™, is a highly granular, bottom-up model that uses multiple data sources, statistical sampling methods, and advanced building energy simulations to estimate the annual subhourly energy consumption of the commercial building stock across the United States.

This document outlines the structure and contents of the ComStock dataset on the Open Energy Data Initiative (OEDI) data lake, describes the file types and how to open them, explains naming conventions, and highlights recent changes and additions, including new upgrade measures and updates to the baseline building stock model. It also provides guidance for properly citing the dataset.

## OEDI Data Lake Contents

The contents of the OEDI data lake are summarized in the table, below.

| Name | Contents |
|---|---|
| building_energy_models | Building energy models, in OpenStudio format, that were run to create the dataset. Note that OpenStudio files can be converted to EnergyPlus IDF files as needed. |
| commercial_gap_model | *To be added after the initial publication of this release.* Estimates the county-level, hourly electricity consumption of Commercial-sector (building and non-building, e.g. street lighting) uses not modeled in ComStock – the “commercial gap”. See Section 5.6 in the [ComStock reference documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/resources.html#references) for more detail. |
| comparison_plots | A dashboard that compares this ComStock release with CBECS 2018 and with advanced metering infrastructure (AMI) data from 9 regions, with the previous release (2025 Release 3) alongside. Open comparison_dashboard.html in a web browser. The data folder holds the data behind its figures, and the folder's README.md and data_dictionary.tsv describe them. |
| component_loads | *To be added after the initial publication of this release.* Files and plots that disaggregate the causes of heating and cooling in ComStock buildings. For more information, please refer to the [Commercial Building Load Components](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/component_loads.html) explanation. |
| geographic_information | Information on various geographies used in the dataset provided for convenience. Includes map files showing the shapes of the geographies (states, PUMAs) used for partitioning and a lookup table mapping between census tracts and various other geographies. |
| metadata_and_annual_results | Building characteristics (age, area, HVAC system type, etc.) and annual results for each building energy models. |
| metadata_and_annual_results_aggregates | Building characteristics (age, area, HVAC system type, etc.) and annual results are aggregated to a specific geography (e.g, state, county, PUMA). Aggregate files combine duplicate models from the reallocation process within each geography, so each building ID appears only once in a state, county or PUMA file, with a weight equal to the sum of all its instances there. The national files combine them within each state: a building ID appears once for each state where it represents buildings, so its national weight is the sum of the weights of its rows. |
| timeseries_aggregates | Aggregate end-use load profiles by building type and geography that can be opened and analyzed in Excel, python, or other common data analysis tools. |
| timeseries_individual_buildings | The raw individual building timeseries data. The file names in this directory correspond to the “bldg_id” column in the metadata_and_annual_results and metadata_and_annual_results_aggregates files. |
| weather | Key weather data parameters in csv format used as an input to run the building energy models to create the dataset, one file per county in the amy2018 folder. [BuildStock_2018_FIPS_HI.zip](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/weather/BuildStock_2018_FIPS_HI.zip) holds the EnergyPlus weather files the building energy models were run with: for each county, an .epw file (the hourly weather), a .ddy file (the design days used to size HVAC equipment) and a .stat file (weather statistics), named by county as the csv files are (for example, G0100010.epw and G0100010_2018.csv). Each building energy model refers to the .epw file of its county. The empty.epw, empty.ddy and empty.stat files belong to no county. |
| data_dictionary.tsv | Describes the column names found in the metadata and timeseries data files. This file also specifies which columns are included in the “basic” and “full” metadata files. |
| enumeration_dictionary.tsv | Expands the definitions of the enumerations used in the metadata files. |
| upgrades_lookup.json | Lookup table with upgrade ID and upgrade name for the given dataset release. |
| measure_name_crosswalk.csv | Relates a universal “Measure ID” and the upgrade IDs and upgrade names (found in upgrades_lookup.json) across dataset releases. |

The commercial_gap_model and component_loads folders are not part of the initial publication of this release and will be added afterwards.

### Metadata and Annual Results File Differences

The ComStock sampling methodology was updated as of 2024 Release 2 (see [new sampling method overview](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/new_sampling_method.html) for more detail). In the new sampling method, a single energy model may be used to represent multiple similar buildings across distinct but comparable geographies through a reallocation process. As a result, there are two types of metadata and annual results files available on OEDI: (1) aggregate files (in **metadata_and_annual_results_aggregates**) that combine duplicate building IDs for a given geography (in the national files, for each state), and (2) non-aggregate files (in **metadata_and_annual_results**) that show all instances of each building ID after the reallocation process.

Files in **metadata_and_annual_results** use the higher-resolution sampling method, retaining all columns, including tract-level attributes like Cambium grid region, ISO/RTO region, and CEJST designation, for detailed regional analysis. Files in **metadata_and_annual_results_aggregates** consolidate duplicate models within each geography and omit columns that cannot be meaningfully aggregated, providing a simpler format suited to broader, less detailed analyses.

### File Types and How to Open

The following table lists the file types included on the ComStock OEDI data lake and provides details for how to open each file type.

| File type | Description | How to Open |
|---|---|---|
| .csv (Comma-Separated Values) | A plain text file that stores tabular data, where each line is a data row and values are separated by commas. | Use spreadsheet software like Excel or Google Sheets, or programmatically with tools like Python’s “pandas.” |
| .csv.gz | A .csv file inside a compressed archive (a tar archive compressed with gzip). Each .csv.gz file in this dataset holds one .csv file of the same name. The metadata and annual results are published in this form and as .parquet. | Extract the .csv file first, with a tool that reads tar archives, then open it as any other .csv file. Opening a .csv.gz directly as a gzip-compressed CSV does not read it correctly. See “Opening the .csv.gz Files”, below. |
| .json (JavaScript Object Notation) | A lightweight, text-based format for storing structured data as key-value pairs; widely used in APIs and configurations. | Open with any text editor or view/edit with code editors like VisualStudioCode; programmatically accessible with Python (json module) or JavaScript. |
| .osm (OpenStudio Model) | A file format used by OpenStudio to define energy models for buildings, including geometry, HVAC, schedules, and loads. | Open with the [OpenStudio](https://openstudio.net/) Application or edit programmatically with the [OpenStudio SDK](https://openstudio-sdk-documentation.s3.amazonaws.com/cpp/OpenStudio-1.12.3-doc/model/html/index.html). Note that OpenStudio files can be converted to EnergyPlus IDF files as needed. |
| .parquet | A columnar storage file format optimized for large-scale data processing, commonly used with big data tools. The file sizes are much smaller than the .csv versions and are therefore easier to download and store. | Use Python libraries like “pyarrow” or “pandas”, or tools like Apache Spark. |
| .tsv (Tab-Separated Values) | Similar to CSV, but uses tabs instead of commas to separate values; used for cleanly formatted tabular data. | Open with Excel, Google Sheets (specifying tab as delimiter), or programmatically using tools such as Python. |
| .zip | A compressed archive that holds several files. This dataset’s one .zip file, in the weather folder, holds the EnergyPlus weather files: .epw (hourly weather), .ddy (design days) and .stat (weather statistics) files, all plain text. | Extract with any zip tool, such as Windows File Explorer or Python’s “zipfile” module. Use an .epw file as the weather file of an OpenStudio or EnergyPlus simulation, or open any of the three with a text editor. |

#### Opening the .csv.gz Files

Each .csv.gz file is a tar archive compressed with gzip that holds one .csv file. This has been the form of the .csv.gz files since 2024 Release 2.

- On the command line (Linux, macOS, and Windows 10 or later): `tar -xzf AK_upgrade0_agg.csv.gz` writes `AK_upgrade0_agg.csv` beside it.
- On Windows, 7-Zip also opens the archive; open the file it shows inside to reach the .csv file.
- In Python:

```python
import tarfile

import pandas as pd

with tarfile.open("AK_upgrade0_agg.csv.gz", "r:gz") as archive:
    member = archive.getmembers()[0]
    df = pd.read_csv(archive.extractfile(member))
```

A tool that treats the file as a gzip-compressed CSV, for example `pandas.read_csv("AK_upgrade0_agg.csv.gz")`, reads it without an error but gives a wrong name for the first column and an extra, empty last row. The .parquet files hold the same data and need no such step.

## Dataset Naming Convention

ComStock releases use the following naming convention.

`<dataset type>_<weather data>_<year of publication>_release_<release number>`

example:   comstock_amy2018_2021_release_1

- dataset type
  - resstock = residential building stock
  - comstock = commercial building stock
- weather data
  - amy2018 = actual meteorological year 2018 (2018 weather data from NOAA ISD, NSRDB, and MesoWest)
  - tmy3 = typical weather from 1991-2005 (see [this publication](https://docs.nlr.gov/docs/fy08osti/43156.pdf) for details)
- year of publication
  - 2021 = dataset was published in 2021
  - 2022 = dataset was published in 2022
  - etc.
- release
  - release_1 = first release of the dataset during the year of publication
  - release_2 = second release of the dataset during the year of publication
  - etc.

## Major Updates to ComStock Baseline

New dataset releases include updates to the ComStock baseline model. Major updates in 2026 Release 1 are highlighted below. For a complete list of baseline changes in this release, see the [GitHub release change log](https://github.com/NatLabRockies/ComStock/releases/tag/2026-1).

- **Baseline model workflow:** The workflow that creates the baseline building energy models was restructured for this release. The restructuring came with many updates to baseline model inputs, defaults, and assumptions across building types. Users comparing baseline results with 2025 Release 3 should expect differences beyond the individual updates listed here.
- **Weights:** In 2025 Release 3, some buildings were counted more than once. A building whose utility serves several states of its sampling region was repeated once per state when bills were attached, each time at full weight. This raised the weights by 5.5% nationally and by up to 77% in a state, and put the floor area 5.4% above CBECS 2018's (5% to 6% in each building type). Each building is now counted once, with the bill of its own state, and the floor area of each building type equals CBECS 2018's. So totals summed over the weights, such as floor area, energy use, emissions and bills, are about 5% lower nationally than in 2025 Release 3 from this correction alone. The states whose floor area fell the most from 2025 Release 3 are Idaho (40% lower), Virginia (39%), North Dakota (37%), Wisconsin (34%) and Iowa (31%). See the [known issue documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_releases_1_2_3_building_weights_known_issue.html) for more information.
- **Hospitals:** The hospital building stock is now based on the American Hospital Association (AHA) 2022 Annual Survey, so that hospital floor area and size reflect what each hospital reports. Hospitals are now represented in all 50 states and the District of Columbia.
- **Retail HVAC system types:** Retail buildings are assigned a variable air volume (VAV) system only when VAV is the only HVAC system type reported in CBECS. Where both VAV and packaged single-zone systems are reported, the packaged single-zone system is now assigned.
- **Warehouse heating setpoint:** The 61°F minimum heating thermostat setpoint for warehouses is restored, which changes natural gas use in warehouses.
- **Occupancy:** The adjustment of occupancy schedules to total building occupancy from the American Time Use Survey (ATUS) is restored.
- **Kitchen equipment:** The counts of kitchen equipment were updated, which better aligns food service energy usage in smaller buildings to CBECS.
- **Commercial refrigeration:** The refrigeration technology level of each building is reported in `in.refrigeration_technology_level`, and the defrost energy of refrigerated cases and walk-ins is reported in four new `out.params.refrigeration_*_defrost_energy..kwh` columns. A refrigeration upgrade measure is new in this release (see New Upgrade Measures, below).
- **Service water heating:** As part of the restructured workflow, hot water draws are now defined per space type rather than per building type, with overrides where a building type uses a space differently (for instance, a restaurant kitchen is assumed to draw more hot water per square foot than a hospital kitchen). Each draw is sized on its space's floor area and follows the space type's hot water schedule, which is derived from its occupancy and the building's hours of operation, and each water heater is sized on all the draws it serves. Service water heating is now modeled in California, where 2025 Release 3 had none (see its [known issue](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2025_release_3_ca_swh_known_issue.html)), and in standalone retail buildings; warehouses still have none. Nationally, baseline service water heating energy is 59% lower than in 2025 Release 3 (127 TBtu against 308), and hot water use (`out.params.hot_water_volume..m3`) is 62% lower; per floor area, full-service restaurants, large offices, strip malls and hospitals fall the most. Against the CBECS 2018 end-use estimate for the building types ComStock models (235 TBtu), 2025 Release 3 was 32% higher and this release is 46% lower; `comparison_plots` gives the comparison by building type. Take this change into account before comparing hot water use per floor area or per occupant across the two releases. The method and each space type's flow rates are in the service water heating section of the reference documentation, whose source for this release is at the ComStock repository's [2026-1 tag](https://github.com/NatLabRockies/ComStock/blob/2026-1/documentation/reference_doc/4_8_service_water_heating.tex).

## New Upgrade Measures

New dataset releases include new upgrade measures as well as all existing measures from the previous releases. The following table summarizes the new upgrade measures introduced in this dataset release. For a full list of available measures and links to detailed documentation, please see the [Upgrade Measures](https://natlabrockies.github.io/ComStock.github.io/docs/upgrade_measures/upgrade_measures.html) page on the ComStock user resource website.

| Measure ID | Measure Name | Description |
|---|---|---|
| hvac_0032 | Standard Performance Heat Pump Rooftop Unit with Original Heating Fuel Backup | This measure is the same as the Standard Performance HP RTU measure with electric resistance backup (hvac_0018, upgrade 4), except that buildings whose original heating fuel is natural gas keep gas as the backup heat source, with the heat pump compressor locked out below 30°F outdoor air temperature. Buildings with electric heating get electric resistance backup with a 0°F lockout, as in hvac_0018. |
| hvac_0033 | Commercial HVAC Challenge Heat Pump Rooftop Unit, 2027 Specification, with Original Heating Fuel Backup | This measure is the same as the Commercial HVAC Challenge HP RTU measure with electric resistance backup (hvac_0021, upgrade 11), except that buildings whose original heating fuel is natural gas keep gas as the backup heat source. The heat pump compressor lockout is -10°F with either backup. |
| hvac_0034 | Commercial HVAC Challenge Heat Pump Rooftop Unit, Typical Performance, with Original Heating Fuel Backup | This measure is the same as hvac_0033 (upgrade 12), except for the heat pump's performance: it represents a typical product that passed the challenge, based on laboratory test data from a middle-performing unit, where hvac_0033 represents a hypothetical unit built to the challenge's 2027 specification. |
| ref_0001 | Commercial Refrigeration Equipment Upgrade | This measure replaces existing commercial refrigeration equipment, including refrigerated cases, walk-ins, and compressors, with new, higher-efficiency equipment. |

## Migrating from 2025 Release 3

A workflow written for 2025 Release 3 needs the changes below to read this release. The two sections that follow give the details.

- **Upgrade IDs:** 61 of the 65 upgrades carried over from 2025 Release 3 have a different upgrade ID, and the file names and `upgrade=` folders hold the new IDs. Match upgrades across releases by Measure ID, not by upgrade ID or name. The new column `in.upgrade_measure_id` holds the Measure ID in every metadata and annual results file, and measure_name_crosswalk.csv lists each measure's upgrade ID and name in each release.
- **Columns:** in the metadata and annual results files, six columns are renamed, eight are replaced, 46 are removed and 29 are added. Their exact names are listed under Changes to Metadata Columns. The columns of the timeseries files are unchanged.
- **Values:** the building characteristics columns hold the same categories as in 2025 Release 3; none were renamed (compared in the national aggregates of the baseline). The `dataset` column, which names the release, reads `ComStock 2026_comstock_amy2018_release_1`.
- **Paths:** the folders, file names and partitions follow the same pattern as in 2025 Release 3, under `2026/comstock_amy2018_release_1`. The one exception is `building_energy_models`, whose upgrade IDs are now unpadded, as OEDI's convention for releases published from 2026 asks: `upgrade=0/bldg0000001-up0.osm.gz`, where 2025 Release 3 has `upgrade=00/bldg0000001-up00.osm.gz`. Upgrades 10 and above are written the same way in both. `weather` also holds a new file, BuildStock_2018_FIPS_HI.zip, with the EnergyPlus weather files the models were run with; the csv files in `weather/amy2018` are the same as in 2025 Release 3.
- **Results:** the baseline results differ from 2025 Release 3 beyond the individual updates listed under Major Updates to ComStock Baseline. In the national metadata aggregates of the baseline, site energy is 8% lower (4,580 TBtu against 4,989), electricity 11% lower and natural gas 3% lower, on 5% less floor area (61.2 billion ft² against 64.5). The difference in floor area comes from the corrected weights (see Weights under Major Updates to ComStock Baseline); per floor area, site energy is 3% lower. By end use, service water heating is 59% lower, exterior lighting 28% lower, refrigeration 26% lower, fans 17% lower, cooling 11% lower and interior equipment 8% lower; interior lighting is about the same, and heating is 10% higher. The dashboard in `comparison_plots` compares both releases with CBECS 2018 by building type, census division, vintage and size.

## Changes to Upgrade IDs and Names

Upgrade IDs are assigned for each release. This release has 70 upgrade IDs, 0 (the baseline) through 69. Of the 65 upgrades carried over from 2025 Release 3, 61 have a different upgrade ID in this release; for example, Wall Insulation was upgrade 48 and is upgrade 52. To compare an upgrade across releases, use its Measure ID in measure_name_crosswalk.csv, not its upgrade ID.

Two upgrades carried over from 2025 Release 3 have a different name in this release:

| Measure ID | Name in 2025 Release 3 | Name in 2026 Release 1 |
|---|---|---|
| hvac_0020 | Standard Performance HP RTU, Electric Backup, 32F Minimum Compressor Lockout | Standard Performance HP RTU, Electric Backup, 32F Lockout |
| hvac_0021 | Commercial HVAC Challenge HP RTU, Electric Backup | Commercial HVAC Challenge HP RTU, Electric Backup, -10F Lockout |

Three more upgrades carry corrected names in this release. In 2025 Release 3 the names of Package 3 (pkg_0003) and Package 4 (pkg_0004) were swapped (KI-030 in [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md)), and Code Envelope (env_0006) appears as `Code_Envelop` in the `in.upgrade_name` column. In this release each of the three is published under the name that matches its contents. Use the Measure ID in measure_name_crosswalk.csv to match these upgrades across releases.

## Changes to Metadata Columns

The data dictionary, [data_dictionary.tsv](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv), describes every column of this release, with its data type and whether it is in the full and the basic files. The metadata and annual results files have 1,330 columns in the full files (1,347 in 2025 Release 3) and 177 in the basic files (195). The lists below are for the full files; they apply to the [metadata_and_annual_results](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2Fmetadata_and_annual_results%2F) files and the [metadata_and_annual_results_aggregates](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2Fmetadata_and_annual_results_aggregates%2F) files alike, and the basic files are covered under Other Changes. The columns of the timeseries files are the same as in 2025 Release 3.

### Renamed Columns

Six columns have a new name and the same meaning: the unit at the end of the name is now in lower case.

| Name in 2025 Release 3 | Name in 2026 Release 1 |
|---|---|
| `out.params.battery_capacity_kwh..kWh` | `out.params.battery_capacity_kwh..kwh` |
| `out.params.battery_max_charge_kw..kW` | `out.params.battery_max_charge_kw..kw` |
| `out.params.battery_max_discharge_kw..kW` | `out.params.battery_max_discharge_kw..kw` |
| `out.params.pump_total_constant_speed_pump_power_w..W` | `out.params.pump_total_constant_speed_pump_power_w..w` |
| `out.params.pump_total_variable_speed_pump_power_w..W` | `out.params.pump_total_variable_speed_pump_power_w..w` |
| `out.params.pv_system_size..kW` | `out.params.pv_system_size..kw` |

### Replaced Columns

Eight columns for the design efficiency of DX cooling and heating equipment are replaced. The new columns report EER2, SEER2 and HSPF2, which are different rating metrics from EER, SEER and HSPF, so their values cannot be compared with those of the columns they replace. In 2025 Release 3 the six EER and SEER columns held zero for every building in every upgrade.

| Column in 2025 Release 3 | Column in 2026 Release 1 |
|---|---|
| `out.params.dx_cooling_design_eer_135_to_240_kbtuh..eer` | `out.params.dx_cooling_design_eer2_135_to_240_kbtuh..eer2` |
| `out.params.dx_cooling_design_eer_240_to_760_kbtuh..eer` | `out.params.dx_cooling_design_eer2_240_to_760_kbtuh..eer2` |
| `out.params.dx_cooling_design_eer_65_to_135_kbtuh..eer` | `out.params.dx_cooling_design_eer2_65_to_135_kbtuh..eer2` |
| `out.params.dx_cooling_design_eer_760_plus_kbtuh..eer` | `out.params.dx_cooling_design_eer2_760_plus_kbtuh..eer2` |
| `out.params.dx_cooling_design_seer_0_to_30_kbtuh..seer` | `out.params.dx_cooling_design_seer2_0_to_30_kbtuh..seer2` |
| `out.params.dx_cooling_design_seer_30_to_65_kbtuh..seer` | `out.params.dx_cooling_design_seer2_30_to_65_kbtuh..seer2` |
| `out.params.dx_heating_design_hspf_0_to_30_kbtuh..hspf` | `out.params.dx_heating_design_hspf2_0_to_30_kbtuh..hspf2` |
| `out.params.dx_heating_design_hspf_30_to_65_kbtuh..hspf` | `out.params.dx_heating_design_hspf2_30_to_65_kbtuh..hspf2` |

### Removed Columns

These 46 columns of 2025 Release 3 are not in this release. Nothing replaces them. Except for `in.energy_code_followed_during_last_ext_lighting_replacement`, each of them held zero for every building in every upgrade of 2025 Release 3.

```text
in.energy_code_followed_during_last_ext_lighting_replacement
out.district_heating.cooling.energy_savings..kwh
out.district_heating.interior_equipment.energy_savings..kwh
out.fuel_oil.interior_equipment.energy_savings..kwh
out.natural_gas.cooling.energy_savings..kwh
out.other_fuel.total.energy_consumption..kwh
out.propane.interior_equipment.energy_savings..kwh
out.district_heating.cooling.energy_consumption_intensity..kwh_per_ft2
out.district_heating.cooling.energy_savings_intensity..kwh_per_ft2
out.district_heating.interior_equipment.energy_consumption_intensity..kwh_per_ft2
out.district_heating.interior_equipment.energy_savings_intensity..kwh_per_ft2
out.fuel_oil.interior_equipment.energy_consumption_intensity..kwh_per_ft2
out.fuel_oil.interior_equipment.energy_savings_intensity..kwh_per_ft2
out.natural_gas.cooling.energy_consumption_intensity..kwh_per_ft2
out.natural_gas.cooling.energy_savings_intensity..kwh_per_ft2
out.propane.interior_equipment.energy_consumption_intensity..kwh_per_ft2
out.propane.interior_equipment.energy_savings_intensity..kwh_per_ft2
out.emissions.district_cooling.interior_equipment..co2e_kg
out.emissions.district_cooling.water_systems..co2e_kg
out.emissions.district_heating.interior_equipment..co2e_kg
out.emissions.fuel_oil.interior_equipment..co2e_kg
out.emissions.propane.interior_equipment..co2e_kg
calc.enduse_group.district_heating.interior_equipment.energy_consumption..kwh
calc.enduse_group.fuel_oil.interior_equipment.energy_consumption..kwh
calc.enduse_group.propane.interior_equipment.energy_consumption..kwh
calc.percent_savings.district_heating.cooling.energy_consumption..percent
calc.percent_savings.district_heating.interior_equipment.energy_consumption..percent
calc.percent_savings.fuel_oil.interior_equipment.energy_consumption..percent
calc.percent_savings.natural_gas.cooling.energy_consumption..percent
calc.percent_savings.propane.interior_equipment.energy_consumption..percent
calc.weighted.district_heating.cooling.energy_consumption..tbtu
calc.weighted.district_heating.interior_equipment.energy_consumption..tbtu
calc.weighted.enduse_group.district_heating.interior_equipment.energy_consumption..tbtu
calc.weighted.enduse_group.fuel_oil.interior_equipment.emissions..co2e_mmt
calc.weighted.enduse_group.fuel_oil.interior_equipment.energy_consumption..tbtu
calc.weighted.enduse_group.propane.interior_equipment.emissions..co2e_mmt
calc.weighted.enduse_group.propane.interior_equipment.energy_consumption..tbtu
calc.weighted.fuel_oil.interior_equipment.energy_consumption..tbtu
calc.weighted.natural_gas.cooling.energy_consumption..tbtu
calc.weighted.propane.interior_equipment.energy_consumption..tbtu
calc.weighted.savings.district_heating.cooling.energy_consumption..tbtu
calc.weighted.savings.district_heating.interior_equipment.energy_consumption..tbtu
calc.weighted.savings.fuel_oil.interior_equipment.energy_consumption..tbtu
calc.weighted.savings.natural_gas.cooling.energy_consumption..tbtu
calc.weighted.savings.propane.interior_equipment.energy_consumption..tbtu
calc.weighted.utility_bills.electricity_bill_num_bills
```

### Added Columns

These 29 columns are new in this release. Their definitions can be found in [data_dictionary.tsv](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv).

```text
applicability.upgrade_refrigeration
in.refrigeration_technology_level
in.upgrade_measure_id
out.utility_bills.electricity_bill_max_intensity..usd_per_ft2
out.utility_bills.electricity_bill_median_high_intensity..usd_per_ft2
out.utility_bills.electricity_bill_median_low_intensity..usd_per_ft2
out.utility_bills.electricity_bill_min_intensity..usd_per_ft2
out.utility_bills.electricity_bill_savings_mean..usd
out.utility_bills.electricity_bill_savings_state_average..usd
out.utility_bills.electricity_bill_savings_state_average_intensity..usd_per_ft2
out.utility_bills.electricity_bill_state_average..usd
out.utility_bills.electricity_bill_state_average_intensity..usd_per_ft2
out.utility_bills.fuel_oil_bill_savings_state_average..usd
out.utility_bills.fuel_oil_bill_state_average..usd
out.utility_bills.natural_gas_bill_savings_state_average..usd
out.utility_bills.natural_gas_bill_state_average..usd
out.utility_bills.propane_bill_savings_state_average..usd
out.utility_bills.propane_bill_state_average..usd
out.utility_bills.total_bill_mean..usd
out.utility_bills.total_bill_savings_mean..usd
out.params.hprtu_air_loops_replaced
out.params.refrigeration_low_temp_case_defrost_energy..kwh
out.params.refrigeration_low_temp_walkin_defrost_energy..kwh
out.params.refrigeration_med_temp_case_defrost_energy..kwh
out.params.refrigeration_med_temp_walkin_defrost_energy..kwh
calc.percent_savings.utility_bills.electricity_bill_state_average_intensity..percent
calc.percent_savings.weighted.utility_bills.electricity_bill_state_average..percent
calc.weighted.electricity.total.peak_demand..gw
calc.weighted.utility_bills.electricity_bill_savings_state_average..billion_usd
```

### Other Changes

- **Basic files:** nine columns are no longer in the basic files and remain in the full files: `out.params.pump_count_hvac_const_spd`, `out.params.pump_count_hvac_var_spd`, `out.params.pump_count_swh_const_spd`, `out.params.pump_count_swh_var_spd`, `out.params.pump_flow_weighted_avg_motor_efficiency`, `out.params.pump_flow_weighted_avg_motor_efficiency_const_spd`, `out.params.pump_flow_weighted_avg_motor_efficiency_var_spd`, `out.params.pump_total_constant_speed_pump_power_w..w`, `out.params.pump_total_variable_speed_pump_power_w..w`. Otherwise the basic files change as the full files do. Of the columns listed above, they hold four of the renamed ones (the three `out.params.battery_*` columns and `out.params.pv_system_size..kw`) and two of the added ones (`applicability.upgrade_refrigeration` and `in.upgrade_measure_id`), and they held 11 of the removed ones.
- **Data types:** 74 columns that held integers now hold floating point numbers (26 `out.utility_bills.*` columns, 47 `out.params.*` columns and `in.airtightness..m3_per_m2_h`), and the six kitchen equipment count columns (`out.params.num_broilers`, `out.params.num_fryers`, `out.params.num_griddles`, `out.params.num_ovens`, `out.params.num_ranges`, `out.params.num_steamers`) hold numbers instead of text.

## Known Issues

There are five known issues with this dataset release, summarized below. The first affects the energy results of primary and secondary schools. The second affects electricity bills, not energy, in the 12 retail choice states and the District of Columbia. The other three do not change the energy totals.

- In primary and secondary school models, the heating and cooling setpoint schedules do not follow the school calendar. They have no summer or holiday period, and on weekends they repeat the weekday hours. School zones are therefore held at occupied setpoints on weekends, on holidays and through the summer, while the occupancy, lighting and plug load schedules drop in summer (classroom occupancy peaks at 10%) and are mostly zero on weekends and holidays. This is unintended and likely overstates the heating and cooling energy of schools. See the [known issue documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/school_setpoint_schedules_known_issue.html) for more information.
- Electricity bills are too low in the 12 states with retail electricity choice (Connecticut, Delaware, Illinois, Maine, Maryland, Massachusetts, New Hampshire, New Jersey, New York, Ohio, Pennsylvania and Rhode Island) and the District of Columbia. Many of the utility rates ComStock uses there, from the Utility Rate Database (URDB), include only the utility's delivery charges and omit the charge for the electricity itself (supply), so bills in these states are on average about 38% below EIA's 2022 average commercial electricity prices. Affected are the URDB-based electricity bills (`out.utility_bills.electricity_bill_min..usd`, `out.utility_bills.electricity_bill_max..usd`, `out.utility_bills.electricity_bill_median_low..usd`, `out.utility_bills.electricity_bill_median_high..usd` and `out.utility_bills.electricity_bill_mean..usd`, with their intensity columns), their energy charge and flat demand charge parts (`out.utility_bills.electricity_energycharge_bill_*` and `out.utility_bills.electricity_demandcharge_flat_bill_*`), `out.utility_bills.total_bill_mean..usd`, and the bill savings of the upgrades calculated from them. Not affected are the state-average electricity bill (`out.utility_bills.electricity_bill_state_average..usd`, annual kWh times the state price) with its intensity and savings columns, the natural gas, propane and fuel oil bills, the bills in the other 38 states, and energy use. A building with no matching utility rate is billed at the state-average price in the URDB-based fields too, so some states look less affected than they are: this applies to 68% of the electricity use in Maine and 39% in New Hampshire. The issue affects ComStock 2024 Release 1 to 2026 Release 1 and will be fixed in a future release. See the [known issue documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/2024_release_1_thru_2026_release_1_retail_choice_electricity_bills_known_issue.html) for more information.
- In upgrades 65, 67 and 68 (Packages 8, 10 and 11), the applicability columns of the measures added to the package are false for every building, although the results include those measures: `applicability.upgrade_add_pvwatts` in Package 8; `applicability.exterior_wall_insulation`, `applicability.roof_insulation_aedg` and `applicability.env_new_aedg_windows` in Packages 10 and 11; and `applicability.light_led` in Package 11. In these packages the added measures are applied only to buildings that receive the package's demand flexibility or geothermal heat pump measure. Use the `applicability` column to find the buildings a package was applied to. See the [known issue documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/package_applicability_columns_known_issue.html) for more information.
- Humidification electricity is included in the electricity totals but has no end-use column, in the annual results and in the timeseries, so the electricity end uses of a building with humidification sum to less than its total. This affects about 1,800 large office models. In the baseline it is about 0.0006% of the stock's electricity (less than 0.001%) and at most 0.8% of any one building's electricity. See the [known issue documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/humidification_electricity_known_issue.html) for more information.
- In 100 counties, `in.cluster_id` and `in.cluster_name` differ from the published cluster definition (`geographic_information/stock_cluster_definition_2023.06.27.csv`). The two columns are in the files under `metadata_and_annual_results/by_state_and_county` and follow the lookup table (`geographic_information/spatial_tract_lookup_table_publish_v10.csv`). The lookup table has the 88 published clusters and nine more, each a part of one published cluster: for example, 13 counties of Colorado's eastern plains are cluster 8 (Colorado Eastern Plains) in the lookup table and cluster 17 (Rural Lower Midwest and High Plains) in the cluster definition. It also has four Texas counties (Victoria, Nueces, Goliad and San Patricio) in cluster 44 where the cluster definition has cluster 58. The 100 counties are in Colorado (24), Oklahoma (23), Texas (16), Virginia (12), Missouri (7), Minnesota (5), Maryland (3), North Dakota (3), Vermont (3), South Dakota (2), Maine (1) and Wisconsin (1), and hold about 0.9% of the buildings and 0.8% of the floor area in the baseline. To use the published clusters for these counties, look up a building's county (`in.nhgis_county_gisjoin`) in the `gisjoin` column of the cluster definition. No energy results are affected. See the [known issue documentation](https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/cluster_definition_mismatch_known_issue.html) for more information.

Issues found after publication are added to [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md), which covers every release in this repository.

## Citation and Data Attribution

### Suggested Citation

Parker, Andrew, et al. 2023. ComStock Reference Documentation. Golden, CO: National Renewable Energy Laboratory. NREL/TP-5500-83819. https://docs.nlr.gov/docs/fy23osti/83819.pdf

### Data Attribution

When using ComStock data in products or reports, kindly use the suggested citation above or “Data includes information from the ComStock™ dataset developed by the National Laboratory of the Rockies (NLR) with funding from the U.S. Department of Energy (DOE).”

### Disclaimer

This disclaimer applies to the ComStock Dataset (“Data”). This Data was created by Alliance for Energy Innovation, LLC (“Alliance”), the manager and operator of the National Laboratory of the Rockies under Contract No. DE-AC36-08GO28308 with the U.S. Department of Energy. This Data is provided for research purposes only, and Alliance has no obligation to update, confirm the accuracy of, or in any way maintain the Data. Any use of or reliance on the Data is at your own risk. THIS DATA IS PROVIDED BY ALLIANCE “AS IS” AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL ALLIANCE OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS DATA, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
