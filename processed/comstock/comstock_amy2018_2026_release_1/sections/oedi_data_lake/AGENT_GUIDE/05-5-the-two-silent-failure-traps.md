<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 5. The two silent-failure traps | lines: 140-192 -->
## 5. The two silent-failure traps

### 5.1 ResStock aggregates for upgrades 29–32 are temporarily in the wrong place

**This is a known publication defect with a fix in progress — check `manifest.json` before coding around it.**

In `2025/resstock_amy2018_release_1` and `2025/resstock_amy2012_release_1`, `upgrades_lookup.json` defines upgrades 0–32, but `timeseries_aggregates/` contains **only 0–28** across all four geographies. Aggregates for upgrades 29–32 were written to a temporary location, `timeseries_aggregates_new_env/`.

Requesting upgrade 30 from `timeseries_aggregates/` produces a key that does not exist — **no data, no exception, no warning**.

These aggregates are being **regenerated under `timeseries_aggregates/upgrade={id}/`** in the standard convention, after which the temporary tree will be deleted. Once that lands, the normal §4 key template covers the full upgrade range and no special handling is needed.

**Until then**, upgrades 29–32 are reachable only at:

```
timeseries_aggregates_new_env/by_state/upgrade={u}/state={STATE}/up{u:02d}-{state}-{building_type}.csv
```

Do **not** hard-code this path — it is temporary and will be removed. Resolve it from the `MISPLACED_AGGREGATES` warning in the release manifest, and prefer to retry the standard path first:

```python
def aggregate_prefix(upgrade_id: int) -> str:
    # Standard location. Falls back to the interim tree only while the
    # MISPLACED_AGGREGATES warning is present in the release manifest.
    return "timeseries_aggregates"
```

The interim tree also **mixes unchunked CSV with chunked Parquet**:

```
up30-ak-single-family_detached.csv
up30-ak-single-family_detached_chunk_1_of_4.parquet
```

Reading one chunk gives you a quarter of the data with no indication anything is missing. Match `_chunk_(\d+)_of_(\d+)` and concatenate all `n`, or use the CSV. The regenerated data will be unchunked CSV only.

### 5.2 Upgrade padding is inverted between ResStock and ComStock — but only below upgrade 10

| Upgrade | ResStock aggregate filename | ComStock aggregate filename |
|---|---|---|
| 0 | `up00-co-…` | `up0-co-…` |
| 9 | `up09-co-…` | `up9-co-…` |
| 10 | `up10-co-…` | `up10-co-…` |

The conventions **agree at and above upgrade 10 and disagree below it**. Code tested on upgrade 10 passes, then silently returns nothing for the baseline. Because the baseline is the most commonly requested scenario, this trap tends to surface in production rather than in testing.

```python
def upgrade_prefix(dataset_type: str, upgrade_id: int) -> str:
    return f"up{upgrade_id:02d}" if dataset_type == "resstock" else f"up{upgrade_id}"
```

---

