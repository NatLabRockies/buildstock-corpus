<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Dictionary files | lines: 228-266 -->
## Dictionary files

**`data_dictionary.tsv`** describes the columns in the metadata and timeseries files. Baseline characteristics start with `in.`, simulation outputs with `out.`, and post-measure characteristics with `upgrade.`. Enumerations are separated by `|`.

**`enumeration_dictionary.tsv`** expands the permitted values for each characteristic.

### One schema for every release

Historically these files had seven different header layouts. ComStock ordered `field_name` before `field_location`, ResStock did the reverse, the enumerations column carried four different names, and in the newest ResStock release it was missing entirely — so no single parser could read them all.

**Every release now has a dictionary on one standardized schema**, with fixed columns in a fixed order:

`field_name` · `field_location` · `data_type` · `units` · `field_description` · `allowable_enumerations`

ComStock adds `in_full_metadata_file` and `in_basic_metadata_file`. `enumeration_dictionary.tsv` is always `metadata_column` · `enumeration` · `enumeration_description`.

Where the standardized file lives depends on the release generation:

| Releases | Standardized file | Original |
|---|---|---|
| 2025 | `data_dictionary.tsv`, `enumeration_dictionary.tsv` | Replaced in place |
| 2021–2024 | `data_dictionary_standardized.tsv`, `enumeration_dictionary_standardized.tsv` | **Unchanged**, still published beside it |

Every standardized file opens with a provenance comment naming what it was derived from. Readers configured with `comment='#'` skip it:

```
# standardized_schema_version=1.0.0 generated=2026-08-05 source=dd-v4
```

`catalog.json` records the original schema variant for every release, so historical files stay interpretable. **Parse by header name, never by column position** — the originals in Tier B still carry their historical layouts.

### Caveats worth knowing

- **Two releases ship no dictionary of their own.** `2025/comstock_amy2018_release_1` and `2025/resstock_amy2012_release_1` carry a copy from their nearest sibling, marked `status=provisional` in the provenance line. Treat a provisional dictionary as approximate until it is verified.
- **`2025/comstock_amy2018_release_2` and `2025/comstock_amy2012_release_2` have a dictionary that lags their data**, carrying the previous generation's column names. Resolve those columns from `2025/comstock_amy2018_release_3`'s dictionary instead. See KI-014.
- **`weight` and the `applicability.*` columns are undocumented** in the 2025 ComStock releases. `weight` is the number of real buildings a model represents and is required for any stock-level total. See KI-015.

Full detail in [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md).

