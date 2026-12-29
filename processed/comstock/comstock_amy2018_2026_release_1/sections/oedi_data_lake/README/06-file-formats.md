<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: File formats | lines: 215-227 -->
## File formats

| Format | Contents | How to read |
|---|---|---|
| `.parquet` | Annual results, individual timeseries | `pandas`, `pyarrow`, Spark |
| `.csv`, `.csv.gz` | Aggregates, weather, annual results | `pandas`, spreadsheet software |
| `.tsv` | Dictionaries. TSV is used so descriptions may contain commas | `pandas` with `sep='\t'` |
| `.json` | Upgrade lookups, catalog, manifests | any JSON reader |
| `.geojson` | Geographic boundaries | `geopandas`, any GIS tool |
| `.osm.gz`, `.zip` | Building energy models | OpenStudio SDK / application |

Some Parquet files in `timeseries_aggregates_new_env/` are split as `<name>_chunk_<i>_of_<n>.parquet` and must be concatenated; reading one chunk yields partial data.

