<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Choosing a release | lines: 39-86 -->
## Choosing a release

Releases live at `<publication_year>/<release_name>/`. **The year in the path is the publication year, not the weather year** — `2025/comstock_amy2012_release_2` is a 2025 publication driven by 2012 weather.

```
<dataset_type>_<weather>_release_<n>
   resstock        amy2018     release_1
```

- **dataset_type** — `resstock` (residential) or `comstock` (commercial)
- **weather** — `amy<year>` actual meteorological year, or `tmy3` typical meteorological year 1991–2005
- **release_\<n\>** — sequence within the publication year. A `release_<n>.<m>` form (used in 2022) is a revision of `release_<n>`.

Releases form **lineages** by dataset type and weather. Each lineage advances independently, so the newest release in one lineage may be years older than another. Pick by lineage, not by the newest year folder.

**The 2025 releases define the intended naming and layout convention.** Releases published before 2025 differ in directory names, partition padding, and file naming. Those differences are historical and are documented rather than corrected — see the per-release entries in `catalog.json` and "Earlier layouts" below.

| Lineage | Current release | Note |
|---|---|---|
| resstock / amy2018 | `2025/resstock_amy2018_release_1` | |
| resstock / amy2012 | `2025/resstock_amy2012_release_1` | No data dictionary; upgrade lookup incomplete |
| resstock / tmy3 | `2024/resstock_tmy3_release_2` | No 2025 release |
| comstock / amy2018 | `2025/comstock_amy2018_release_3` | |
| comstock / amy2012 | `2025/comstock_amy2012_release_2` | |
| comstock / tmy3 | `2021/comstock_tmy3_release_1` | Not updated since 2021 |

**AMY** files contain measured weather from a specific year and are appropriate where weather events must be realistically synchronised across locations. **TMY3** files contain typical weather and are appropriate where an average load profile is wanted; TMY3 weather is **not** synchronised between locations — one location may be in a heat wave while a neighbour is mild.

### Prefixes that are not releases

`2021/EULP TAG Meeting Presenations/` holds Technical Advisory Group presentations, not data. Automated consumers should filter to entries where `kind == "data_release"` in `catalog.json`.

### One anomalous release

Everything described in this README applies to the 22 releases that follow the standard conventions. **`2024/resstock_dataset_2024.1/` does not, and is the sole exception.**

**It contains no timeseries data of any kind** — no `timeseries_aggregates/`, no `timeseries_individual_buildings/`, and no `building_energy_models/`. It is an annual-results-only release: 5.9 TB across 30,055 objects, covering 260 upgrade packages, comprising metadata, annual results by state and national, weather, and geographic information.

It also differs in three other ways:

- Its contents are nested one level deeper than every other release, under `resstock_tmy3/`.
- It has no `upgrades_lookup.json`. Upgrades are described in `Measure Package Index.csv` by decimal package number (`1.01`–`15.28`), while the data files use sequential integers (`upgrade1.parquet`–`upgrade260.parquet`). A crosswalk between the two is not currently published, so the upgrade numbering cannot be resolved.
- An `UnderConstruction.txt` at its root states that available data is ready to use and that building models were expected "by May 3rd"; no year is given and the prefix has not changed since 2024.

Its data dictionary and enumeration dictionary are present and valid, so column-level interpretation is sound.

This release is marked `kind: "anomalous_release"` in `catalog.json`, with its full deviation list under `repository.anomaly_notes`. Treat it as a special case; the conventions documented elsewhere in this README are not written to accommodate it.

