<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 2. Pick a release — and note that "latest year" is not "latest release" | lines: 36-77 -->
## 2. Pick a release — and note that "latest year" is not "latest release"

Releases live at `<year>/<release_name>/`, where the year is the **publication** year, not the weather year. Both appear in the path and they are frequently different: `2025/comstock_amy2012_release_2` is a 2025 publication using 2012 weather.

Release names follow `<dataset_type>_<weather>_release_<n>`:

- `dataset_type` — `resstock` (residential) or `comstock` (commercial)
- `weather` — `amy<year>` (actual meteorological year, synchronised across locations) or `tmy3` (typical, **not** synchronised — one location can be in a heat wave while its neighbour is mild)
- `release_<n>` — sequence within the publication year. A `release_1.1` form also exists in 2022 and is a revision of `release_1`.

`2021/EULP TAG Meeting Presenations/` is a presentation archive, not a release. Filter to `kind == "data_release"` in `catalog.json`.

### The one anomalous release

Everything else in this guide applies to the 22 conforming releases. **`2024/resstock_dataset_2024.1/` is the sole exception** and is marked `kind: "anomalous_release"`.

**It contains no timeseries data at all** — no `timeseries_aggregates/`, no `timeseries_individual_buildings/`, no `building_energy_models/`. It is annual-results-only: 5.9 TB across 30,055 objects covering 260 upgrade packages, holding `metadata/`, `metadata_and_annual_results/` (by state and national), `weather/`, and `geographic_information/`.

Two further traps if you do use it:

- **Content is nested one level deeper than every other release**, under `resstock_tmy3/`. The path is `2024/resstock_dataset_2024.1/resstock_tmy3/metadata_and_annual_results/…`. Code assuming `<year>/<release>/<directory>/` finds nothing.
- **There is no `upgrades_lookup.json`.** Upgrades are described in `Measure Package Index.csv` using decimal package numbers (`1.01` … `15.28`), while the files are `upgrade1.parquet` … `upgrade260.parquet`. **No crosswalk between the two schemes is published**, so you cannot determine which measure package a given `upgradeN.parquet` represents. Treat the upgrade numbering as unresolved.

Its `data_dictionary.tsv` and `enumeration_dictionary.tsv` are present and valid, so column-level interpretation is sound. The key templates in §4 do **not** apply to it.

### Current release per lineage

| Lineage | Current | Notes |
|---|---|---|
| `resstock_amy2018` | `2025/resstock_amy2018_release_1` | Recommended residential AMY |
| `resstock_amy2012` | `2025/resstock_amy2012_release_1` | Dictionary is a **provisional copy** from the AMY2018 sibling. Upgrade lookup incomplete |
| `resstock_tmy3` | `2024/resstock_tmy3_release_2` | No 2025 TMY3 ResStock release |
| `comstock_amy2018` | `2025/comstock_amy2018_release_3` | Recommended commercial AMY |
| `comstock_amy2012` | `2025/comstock_amy2012_release_2` | Numbered `release_2` with no `release_1` in this lineage. **Do not use for Hawaii** — see §7 |
| `comstock_tmy3` | `2021/comstock_tmy3_release_1` | **2021 only.** Lineage not updated since |

> **Trap — silent staleness.** `2025/` contains six releases across four lineages. Choosing "the newest thing under 2025/" gives you a ComStock AMY2012 release when you wanted TMY3, whose only version is from 2021. Resolve by lineage, never by year.

**Every current release has at least one results-affecting known issue.** Resolving the lineage is step one; §7 is step two, and it is not optional.

---

