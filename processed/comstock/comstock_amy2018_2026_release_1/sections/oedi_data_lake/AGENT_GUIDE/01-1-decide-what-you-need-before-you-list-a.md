<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 1. Decide what you need before you list anything | lines: 20-35 -->
## 1. Decide what you need before you list anything

`ListObjectsV2` against this repository is expensive and misleading. One directory holds 347,147 objects. Resolve your target from the tables in this guide, then fetch a single key.

| You want | Directory | Granularity |
|---|---|---|
| Building characteristics + annual energy | `metadata_and_annual_results/` | One row per building per upgrade |
| Load shapes for a geography | `timeseries_aggregates/` | 15-minute, summed over buildings |
| Load shape for one building | `timeseries_individual_buildings/` | 15-minute, one building |
| The simulation input model | `building_energy_models/` | One model per building per upgrade |
| Weather driving the simulation | `weather/` | Hourly, per county |

**Sample-size caveat.** A single row is not a household or a building; it is a weighted sample. The ResStock team recommends **at least 1,000 dwelling models** before drawing a conclusion, to hold uncertainty near 15%. County-level aggregates in sparsely populated counties may rest on single-digit model counts and will look implausible. Always read the `models_used` column before trusting an aggregate.

---

