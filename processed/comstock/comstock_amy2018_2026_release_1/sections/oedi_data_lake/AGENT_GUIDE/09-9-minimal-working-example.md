<!-- comstock comstock_amy2018_2026_release_1 | oedi_data_lake | AGENT_GUIDE.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md?versionId=ZYejoXL9d2.36t1s4mgTYZMvycK.IP31 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/AGENT_GUIDE.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_data_lake/AGENT_GUIDE.md | section: 9. Minimal working example | lines: 318-346 -->
## 9. Minimal working example

```python
import boto3, pandas as pd, io

s3 = boto3.client("s3", region_name="us-west-2")
BUCKET = "oedi-data-lake"
ROOT = "nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/"
REL = "2025/resstock_amy2018_release_1/"          # resolve by lineage, not by year

def agg_key(upgrade, state, building_type, dataset_type="resstock",
            tree="timeseries_aggregates"):
    # tree defaults to the standard location. Override only for upgrades 29-32
    # in the 2025 ResStock releases, until the regeneration in KI-001 lands.
    up = f"up{upgrade:02d}" if dataset_type == "resstock" else f"up{upgrade}"
    return (f"{ROOT}{REL}{tree}/by_state/upgrade={upgrade}/state={state.upper()}/"
            f"{up}-{state.lower()}-{building_type}.csv")

key = agg_key(0, "CO", "single-family_detached")
body = s3.get_object(Bucket=BUCKET, Key=key)["Body"].read()
df = pd.read_csv(io.BytesIO(body))

print(df["models_used"].iloc[0], "models in this aggregate")
if df["models_used"].iloc[0] < 1000:
    print("WARNING: below the 1,000-model guidance; treat conclusions as indicative")
```

---

