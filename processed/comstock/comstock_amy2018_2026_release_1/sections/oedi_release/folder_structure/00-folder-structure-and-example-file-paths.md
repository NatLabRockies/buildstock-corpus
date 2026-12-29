<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | folder_structure.json | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/?list-type=2&delimiter=/&prefix=nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/ | publication_url: https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2F | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/folder_structure.md | section: Folder structure and example file paths of 2026/comstock_amy2018_release_1 on the OEDI data lake | lines: 2-9 -->
# Folder structure and example file paths of 2026/comstock_amy2018_release_1 on the OEDI data lake

A map of this release's folder on the OEDI data lake, made by listing the public bucket on 2026-12-29 (108 list requests). Every path below was returned by the bucket on that day; none is inferred from a naming rule. Paths are relative to the release folder:

<https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/>

The URL of a file is that address followed by the file's path. A folder named `name=value` (`upgrade=0`, `state=AK`) is a partition: one folder per value. Only the first value of each partition was walked, in the bucket's key order, so `10` sorts before `2`; the count and the first values are given, and the other values' folders are laid out the same way. A count ending in `+` is a lower bound: the folder holds more than 5,000 entries, and counting stopped there.

