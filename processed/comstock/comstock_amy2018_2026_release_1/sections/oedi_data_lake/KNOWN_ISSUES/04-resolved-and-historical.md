<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | KNOWN_ISSUES.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md?versionId=Q93Sw8m2cHe1KY9Swows3kVp36ccK3Ws | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/KNOWN_ISSUES.md | section: Resolved and historical | lines: 602-628 -->
## Resolved and historical

### KI-100 · Kiva foundation model bug
**Severity:** Significant · **Identified:** 2024-03-26 · **Affects results:** **Yes**
**Status: will not be changed — fixed in the code for later releases, but the affected 2022 data is still published and will not be regenerated**

**Affected:** `2022/resstock_amy2012_release_1`, `2022/resstock_amy2012_release_1.1`, `2022/resstock_amy2018_release_1`, `2022/resstock_amy2018_release_1.1`, `2022/resstock_tmy3_release_1`, `2022/resstock_tmy3_release_1.1`

During the transition to OpenStudio-HPXML v1.5.0, OpenStudio 3.5.0, and EnergyPlus 22.2, a bug in the Kiva foundation model was identified and fixed. The fix improves foundation heat transfer by setting better initial temperature conditions based on foundation type and insulation level.

The bug was present in the code that generated the six releases above. It affects both baseline and upgrade simulations, and is most apparent in about **11% of models**, where the foundation slab temperature initial condition differs between the baseline and the upgrade run. It affects heating and cooling energy early in the year, since HVAC loads depend on foundation temperature and heat transfer rates.

**Consequence.** Those simulations show **unexpected savings values**, because slab heat transfer differs between baseline and upgrade even though the upgrade should not have affected it.

**Recommendation.** For savings analysis, use a later ResStock release. Fixed in all releases from 2024 onward.

### 2022-06-07 · Energy use intensity in residential individual timeseries
Corrected in the residential AMY2018 and TMY3 individual building timeseries files. Earlier results did not have unit conversions correctly applied.

### 2022-06-02 · Residential demand results
Corrected in the residential AMY2018 and TMY3 `metadata.parquet` and `metadata.tsv`. Earlier results were a factor of four too high.

### 2022-03-07 · Commercial aggregates and units
Corrected all commercial aggregates in the AMY2018 and TMY3 datasets, where some end uses were blank and end-use totals therefore did not match fuel totals. Corrected units in the commercial `data_dictionary.tsv`; all energy consumption is in kWh. Corrected total site energy consumption from million Btu to kWh.

---

