<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: Agent Guide: End Use Load Profiles for the U.S. Building Stock | lines: 2-19 -->
# Agent Guide: End Use Load Profiles for the U.S. Building Stock

**Audience:** automated consumers — LLM agents, pipelines, and scripts with S3 read access and no human to ask.
**Bucket:** `oedi-data-lake`, region `us-west-2`, public read, no requester-pays.
**Root prefix:** `nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/`
**Verified:** 2026-08-05. Every key in this guide was confirmed to exist.

> **Read this before writing any key.** This repository contains three traps that fail
> silently — returning no data and no error rather than an exception — in §2, §5.1 and
> §5.2. All three have caused wrong answers.
>
> §7 is a fourth kind of failure and the one most likely to bite you: **13 known issues
> affect published results**, and reading the affected columns returns numbers that look
> entirely normal. Nothing in the data signals it. Check `known_issues` in the release
> manifest before you trust any figure.

---

