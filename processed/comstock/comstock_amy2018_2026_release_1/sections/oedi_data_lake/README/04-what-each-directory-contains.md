<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: What each directory contains | lines: 191-206 -->
## What each directory contains

**metadata_and_annual_results** — Building characteristics (vintage, floor area, HVAC type, etc.) and annual energy consumption by end use and fuel, one row per building per upgrade. Described by `data_dictionary.tsv` and `enumeration_dictionary.tsv`.

**timeseries_aggregates** — Summed energy consumption for all buildings of a given type in a geography, at 15-minute resolution. Each file includes `models_used` (number of models in the aggregate) and `units_represented` (residential, dwelling units) or `floor_area_represented` (commercial, ft²).

> **Warning.** In sparsely populated counties the number of models behind an aggregate may be in single digits, making the profile unrealistic. Check `models_used` before use. To limit uncertainty to roughly 15%, at least 1,000 individual dwelling models are recommended for a conclusion.

**timeseries_individual_buildings** — Raw per-building 15-minute timeseries. This is a very large number of files. Filenames correspond to the `bldg_id` column in the annual-results files.

**building_energy_models** — The models that were run, in [OpenStudio](https://www.openstudio.net/) format for ComStock and older ResStock, and HPXML for recent ResStock. These use the [EnergyPlus](https://energyplus.net/) simulation engine.

**weather** — Key weather parameters used to drive the simulations, in CSV rather than EnergyPlus EPW format for easier analysis. **Weather timestamps are local standard time**, a different basis from the results files.

**geographic_information** — GeoJSON boundaries for states and PUMAs, and a lookup table mapping census tracts to other geographies.

