<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 3. Resolve upgrades before building keys | lines: 78-93 -->
## 3. Resolve upgrades before building keys

Every release ships `upgrades_lookup.json` at its root: a flat `{"0": "Baseline", "1": "...", ...}`. Upgrade `0` is always the baseline existing stock.

```
<release_prefix>/upgrades_lookup.json
```

Upgrade counts range from 1 (2021) to 66 (`2025/comstock_amy2018_release_3`). Upgrade IDs are **not stable across releases** — upgrade 5 in one release is not upgrade 5 in another. Use `measure_name_crosswalk.csv`, where present, to map a measure across releases.

> **Trap — the lookup can be wrong.** In `2025/resstock_amy2012_release_1`, `upgrades_lookup.json` defines IDs 0–28, but partitions `upgrade=29` through `upgrade=32` exist on disk. Treat the lookup as a starting point, not as authoritative, and reconcile against the partitions you actually intend to read.
>
> Some releases also have interior gaps — `2023/comstock_amy2018_release_1` has no upgrade 4; `2024/comstock_amy2018_release_1` has neither 4 nor 30. A gap is not an error to retry.

---

