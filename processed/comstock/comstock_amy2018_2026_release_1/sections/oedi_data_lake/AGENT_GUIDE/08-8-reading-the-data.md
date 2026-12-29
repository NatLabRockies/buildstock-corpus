<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 8. Reading the data | lines: 287-317 -->
## 8. Reading the data

**Column prefixes.** `in.` baseline characteristic, `out.` simulation output, `upgrade.` post-measure characteristic where it differs from baseline.

**Dictionaries.** Every release carries a dictionary on one standardized schema:
`field_name, field_location, data_type, units, field_description, allowable_enumerations`,
plus `in_full_metadata_file` and `in_basic_metadata_file` for ComStock. The 2025 releases
carry it as `data_dictionary.tsv`; earlier releases keep their original file unchanged and
add `data_dictionary_standardized.tsv` beside it — prefer the standardized one. Both open with a
provenance comment, so read with `comment='#'`:

```python
dd = pd.read_csv(key, sep="	", comment="#")
```

`field_name` matches the Parquet column exactly, including any trailing `..unit`. Two
caveats: parse by header name rather than position, because the untouched pre-2025
originals still carry seven different layouts; and a dictionary whose provenance line says
`status=provisional` was copied from a sibling release and is indicative, not authoritative
(`standardized_schema: false` in `catalog.json` marks the same thing).

**Units.** Energy is kWh. Verify against the dictionary for the specific release — units were corrected in the 2021 datasets in March 2022, so older cached copies may disagree with the current files.

**Timestamps.** Aggregate and timeseries timestamps are **15-minute period-ending in EST**: `2018-01-01 00:30:00` covers 00:15:00–00:30:00 EST. Weather file timestamps are **local standard time** — a different basis. Do not join the two without converting.

**Aggregate columns.** `models_used` is the number of simulated models in the aggregate. `units_represented` (residential) or `floor_area_represented` in ft² (commercial) is what the aggregate scales to. To reproduce an aggregate's membership, filter the annual-results file on the same geography and building type.

**Geographic identifiers.** Counties and PUMAs use GISJOIN identifiers (`G0200130`); states use two-letter postal abbreviations. The census-tract lookup is in `geographic_information/`, but **the filename differs by dataset**: ResStock 2025 ships `spatial_tract_lookup_table.csv`, ComStock 2025 ships `spatial_tract_lookup_table_publish_v10.csv`. ComStock additionally ships `map_of_pumas_whole_us.geojson`, which ResStock does not. Resolve the filename by listing the directory — it holds fewer than ten objects, so this is the one place listing is cheap.

---

