<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md?versionId=oLSaufCSAqtxpODUUXBzboJ7t6b58Bs5 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/README.md | section: OEDI Data Lake Contents | lines: 12-74 -->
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

