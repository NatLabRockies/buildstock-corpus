<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 4. Key construction | lines: 94-139 -->
## 4. Key construction

Placeholders: `{STATE}` uppercase (`CO`), `{state}` lowercase (`co`), `{u}` the upgrade integer.

### ResStock — `2025/resstock_amy2018_release_1`

| Content | Key template |
|---|---|
| Annual results, per state | `metadata_and_annual_results/by_state/full/csv/state={STATE}/{STATE}_upgrade{u}.csv.gz` |
| Annual results, national | `metadata_and_annual_results/national/full/parquet/upgrade{u}.parquet` |
| Aggregates | `timeseries_aggregates/by_state/upgrade={u}/state={STATE}/up{u:02d}-{state}-{building_type}.csv` |
| Individual timeseries | `timeseries_individual_buildings/by_state/upgrade={u}/state={STATE}/{bldg_id}-{u}.parquet` |
| Building model | `building_energy_models/upgrade={u}/bldg{bldg_id:07d}-up{u:02d}.zip` |
| Weather | `weather/state={STATE}/{county_gisjoin}_2018.csv` |

Upgrades 29–32 do not currently resolve under `timeseries_aggregates/` — see §5.1.

Building types: `mobile_home`, `multi-family_with_2_-_4_units`, `multi-family_with_5plus_units`, `single-family_attached`, `single-family_detached`.

### ComStock — `2025/comstock_amy2018_release_3`

| Content | Key template |
|---|---|
| Annual results, per county | `metadata_and_annual_results/by_state_and_county/full/parquet/state={STATE}/county={gisjoin}/{STATE}_{gisjoin}_upgrade{u}.parquet` |
| Annual results, per county, basic | `metadata_and_annual_results/by_state_and_county/basic/parquet/state={STATE}/county={gisjoin}/{STATE}_{gisjoin}_upgrade{u}_basic.parquet` |
| Annual results, aggregated | `metadata_and_annual_results_aggregates/national/full/parquet/upgrade{u}_agg.parquet` |
| Aggregates | `timeseries_aggregates/by_state/upgrade={u}/state={STATE}/up{u}-{state}-{building_type}.csv` |
| Individual timeseries | `timeseries_individual_buildings/by_state/upgrade={u}/state={STATE}/{bldg_id}-{u}.parquet` |
| Building model | `building_energy_models/upgrade={u:02d}/bldg{bldg_id:07d}-up{u:02d}.osm.gz` |
| Weather | `weather/amy2018/{county_gisjoin}_2018.csv` |

ComStock offers a `basic/` alongside `full/` under `metadata_and_annual_results*`; ResStock offers only `full/`. `basic` is a reduced column set — check `in_basic_metadata_file` in the data dictionary — and its filenames carry a `_basic` suffix that `full` does not.

Note the ComStock annual-results path carries **two extra partition levels** (`state=`/`county=`) that the ResStock equivalent does not, and repeats both values in the filename.

Verified examples:

```
…/2025/resstock_amy2018_release_1/timeseries_aggregates/by_state/upgrade=0/state=CO/up00-co-single-family_detached.csv
…/2025/comstock_amy2018_release_3/timeseries_aggregates/by_state/upgrade=0/state=CO/up0-co-fullservicerestaurant.csv
…/2025/resstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=0/state=AK/100102-0.parquet
…/2025/comstock_amy2018_release_3/metadata_and_annual_results/by_state_and_county/full/parquet/AK_G0200130_upgrade0.parquet
```

---

