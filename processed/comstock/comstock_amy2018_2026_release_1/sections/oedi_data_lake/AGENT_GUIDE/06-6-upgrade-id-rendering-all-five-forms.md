<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 6. Upgrade ID rendering, all five forms | lines: 193-211 -->
## 6. Upgrade ID rendering, all five forms

The same upgrade is written five different ways within one release. Never reuse a rendering across directories.

| Location | ResStock | ComStock |
|---|---|---|
| Partition directory, timeseries | `upgrade=0` | `upgrade=0` |
| Partition directory, models | `upgrade=0` | `upgrade=00` |
| Aggregate filename | `up00-` | `up0-` |
| Model filename | `-up00.zip` | `-up00.osm.gz` |
| Individual timeseries filename | `-0.parquet` | `-0.parquet` |
| Annual results filename | `_upgrade0.csv.gz` | `_upgrade0.parquet` |

Note the two that differ *within* ComStock: the partition directory is padded for models and unpadded for timeseries.

`bldg_id` is likewise rendered two ways: **zero-padded to 7** in model filenames (`bldg0000001-…`) and **unpadded** everywhere else (`100102-0.parquet`).

---

