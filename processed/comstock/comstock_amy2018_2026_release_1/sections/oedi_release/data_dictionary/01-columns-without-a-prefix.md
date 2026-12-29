<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | data_dictionary.tsv | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv?versionId=Iy0ct1p01D4WpoKcRDP3A55Xt12GG282 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/data_dictionary.md | section: Columns without a prefix | lines: 14-34 -->
## Columns without a prefix

8 columns with no `in.`, `out.` or `calc.` prefix.

`applicability` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if an upgrade measure was applicable to model if an upgrade was run

`bldg_id` (data type: integer; units: n/a; in_basic_metadata_file: true): ID number for model

`completed_status` (data type: string; units: n/a; in_basic_metadata_file: false): Simulation completion status
Allowable enumerations: `Success|Fail|Invalid`

`county` (data type: string; units: n/a; in_basic_metadata_file: true): NHGIS county identifier; Hive partition column in partitioned Parquet files (corresponds to in.nhgis_county_gisjoin)

`dataset` (data type: string; units: n/a; in_basic_metadata_file: false): The name of the ComStock run primarily for comparing multiple runs

`state` (data type: string; units: n/a; in_basic_metadata_file: true): State postal abbreviation; Hive partition column in partitioned Parquet files (corresponds to in.state)

`upgrade` (data type: integer; units: n/a; in_basic_metadata_file: true): ID of upgrade including 00 for Baseline

`weight` (data type: float; units: n/a; in_basic_metadata_file: true): The number of real buildings that this model represents in the U.S. building stock

