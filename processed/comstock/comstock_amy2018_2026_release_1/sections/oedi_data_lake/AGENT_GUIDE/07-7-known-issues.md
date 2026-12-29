<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 7. Known issues | lines: 212-286 -->
## 7. Known issues

**Do not read this section as the list.** It tells you how to obtain the list, because
the list changes and a copy in a guide goes stale. There are 32 known issues across the
repository; 13 affect published results.

### Get them programmatically

Every release manifest carries the issues affecting that release, so one fetch answers
the question for the release you are using:

```python
man = json.loads(s3.get_object(Bucket=B, Key=PREFIX + "manifest.json")["Body"].read())

blocking = [i for i in man["known_issues"] if i["affects_results"]]
if blocking:
    for i in blocking:
        print(i["id"], i["severity"], i["summary"], i["detail_url"])
```

The same information is in `catalog.json` as `known_issues[]`, keyed to releases by
`releases[].known_issue_ids` — use that when comparing releases before choosing one.

**Check `warnings` too.** A release whose results are affected carries a
`KNOWN_ISSUES_AFFECT_RESULTS` warning as its **first** warning. If you check only one
field, check that one:

```python
if any(w["code"] == "KNOWN_ISSUES_AFFECT_RESULTS" for w in man["warnings"]):
    ...   # stop and read known_issues before using the numbers
```

### Fields you will need

| Field | Meaning |
|---|---|
| `affects_results` | `true` means the **numbers** are affected, not merely their documentation. Treat as blocking until you have read the detail |
| `severity` | `critical`, `significant`, `caution`, `informational` |
| `status` | `open`, `resolved`, `partially_resolved`, `wont_fix`, `fix_in_progress`, `inherent`. `wont_fix` means the workaround **is** the answer — no corrected release is coming |
| `source` | `upstream` means the entry is a summary of an authoritative ResStock or ComStock page; `detail_url` has the full text, magnitudes and workarounds |
| `detail_url` | Follow it before acting. The summaries here are deliberately short |

`KNOWN_ISSUES.md` at the repository root carries the prose version, with worked
examples for the issues that need one.

### What affects results in the releases you are most likely to use

Generated from `catalog.json`; current as of the `status_date` in that file.

| Release | Issue | What it does |
|---|---|---|
| `2024/resstock_tmy3_release_2` | `resstock-2024r2-electricity-energy-bills` | Electricity and energy bills were computed from three different rate sets, so bills are internally inconsistent and bill SAVINGS can be nonsensical -- a bill can rise while consumption falls. |
| ″ | `resstock-2024r2-measure-applicability` | Dual-fuel heat pump measures (upgrades 4, 9 and 14) are marked not-applicable for a subset of models that should have received them, so their upgrade results equal the baseline. |
| ″ | `resstock-wall-type-maine` | Maine wall types are mis-characterised in the source assessor data, showing far more masonry and far less wood framing than local experts expect. |
| `2025/comstock_amy2012_release_2` | `comstock-2025r2-package-naming` | Results for package 6 (Demand Flexibility) and package 9 (Geothermal Heat Pump) were swapped. |
| ″ | `comstock-2025r2-hawaii-amy2012-weather` | The AMY2012 weather files for Hawaii contain temperatures below freezing, which does not occur there. |
| `2025/comstock_amy2018_release_3` | `comstock-2025r3-california-swh` | Service water heating was not modeled in any California buildings due to a workflow error. |
| `2025/resstock_amy2012_release_1` | `resstock-2025r1-electric-panel-capacity` | Electric panel capacity outputs are WRONG where an HVAC measure is a like-for-like replacement: the NEC load calculation counts the replacement as a new load, so panel constraints are overstated. |
| ″ | `resstock-wall-type-maine` | Maine wall types are mis-characterised in the source assessor data, showing far more masonry and far less wood framing than local experts expect. |
| `2025/resstock_amy2018_release_1` | `resstock-2025r1-electric-panel-capacity` | Electric panel capacity outputs are WRONG where an HVAC measure is a like-for-like replacement: the NEC load calculation counts the replacement as a new load, so panel constraints are overstated. |
| ″ | `resstock-wall-type-maine` | Maine wall types are mis-characterised in the source assessor data, showing far more masonry and far less wood framing than local experts expect. |

10 results-affecting issues across the 5 current releases. Every release also carries issues that do not affect results — read the full `known_issues` array in its manifest rather than only this table.

**Two patterns worth internalising.** A results-affecting issue is not always a wrong
number in the column you are reading — `comstock-2025r3-package-naming` and
`comstock-2025r2-package-naming` are *label* swaps, so the results are right and the
name attached to them is wrong. Resolve upgrade identity from `upgrades_lookup.json`,
never from a name embedded in a results file. And several issues are scoped by
geography rather than by column: Hawaii in ComStock AMY2012, California in several
ComStock releases, Maine in every ResStock release. A national aggregate can be sound
while the state you actually care about is not.

---

