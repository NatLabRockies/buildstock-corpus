<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md?versionId=oLSaufCSAqtxpODUUXBzboJ7t6b58Bs5 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/README.md | section: Dataset Naming Convention | lines: 75-97 -->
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

