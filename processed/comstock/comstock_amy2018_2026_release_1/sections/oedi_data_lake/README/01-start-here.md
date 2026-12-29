<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md?versionId=DDOYhZywGyJoyg3h3LNnZehnnr3sF7fL | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/README.md | section: Start here | lines: 13-38 -->
## Start here

| If you are | Read |
|---|---|
| A person exploring the data | This file, then the README inside the release you choose |
| Writing code or an automated agent | [`catalog.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.json) → the release's `manifest.json` → [`AGENT_GUIDE.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md) |
| Checking whether a release has problems | [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md) |

`catalog.json` is machine-generated from the bucket and lists every release with its status, upgrades, dictionaries, and known issues. Prefer it to listing the bucket: some directories hold over 300,000 objects.

### Files at this level

| File | What it is |
|---|---|
| [`catalog.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.json) | Every release: status, successor, upgrades, dictionaries, known issues, manifest pointer |
| [`catalog.schema.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/catalog.schema.json) | JSON Schema for `catalog.json` (Draft 2020-12) |
| [`manifest.schema.json`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/manifest.schema.json) | JSON Schema for each release's `manifest.json` |
| [`KNOWN_ISSUES.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/KNOWN_ISSUES.md) | Every known defect, across all releases, with severity and workarounds |
| [`AGENT_GUIDE.md`](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md) | Key construction, release selection and unit semantics, written for automated consumers |

Both JSON files carry a `$schema` pointer to the schema above, so a validator resolves it without configuration:

```bash
check-jsonschema --schemafile catalog.schema.json catalog.json
```

