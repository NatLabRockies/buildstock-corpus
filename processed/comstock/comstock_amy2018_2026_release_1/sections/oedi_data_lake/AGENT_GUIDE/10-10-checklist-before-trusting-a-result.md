<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 10. Checklist before trusting a result | lines: 347-360 -->
## 10. Checklist before trusting a result

1. Release resolved **by lineage**, not by the newest year prefix.
2. Release manifest checked for a `KNOWN_ISSUES_AFFECT_RESULTS` warning, and every
   `known_issues` entry with `affects_results: true` read and its `detail_url` followed.
3. Upgrade ID confirmed to exist **in the specific directory** you are reading, not just in `upgrades_lookup.json`.
4. For ResStock upgrades 29–32, the release manifest checked for a `MISPLACED_AGGREGATES` warning, and any `_chunk_i_of_n` files concatenated if the interim path is still in use.
5. Upgrade prefix padded correctly for the dataset type (`up00` ResStock, `up0` ComStock).
6. Dictionary read with `comment='#'`, parsed **by header name** never by position, and
   checked for `status=provisional` in its provenance line.
7. `models_used` inspected against the 1,000-model guidance.
8. Timestamp basis reconciled — EST period-ending for results, local standard time for weather.
9. Geographic scope checked against §7: Hawaii, California and Maine each have issues
   confined to one state, which a national total will hide.
