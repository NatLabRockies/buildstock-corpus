<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Units and timestamps | lines: 287-292 -->
## Units and timestamps

- Energy consumption is in **kWh** unless the release's `data_dictionary.tsv` says otherwise.
- Results timestamps are **15-minute period-ending in EST**: `2018-01-01 00:30:00` covers 00:15:00–00:30:00 EST.
- Weather timestamps are **local standard time**. Convert before joining weather to results.

