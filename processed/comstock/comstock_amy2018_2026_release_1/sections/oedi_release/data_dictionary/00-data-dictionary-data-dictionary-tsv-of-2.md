<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | data_dictionary.tsv | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv?versionId=Iy0ct1p01D4WpoKcRDP3A55Xt12GG282 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/data_dictionary.md | section: Data dictionary (data_dictionary.tsv) of 2026/comstock_amy2018_release_1 | lines: 2-13 -->
# Data dictionary (data_dictionary.tsv) of 2026/comstock_amy2018_release_1

The data dictionary published with this release on the OEDI data lake, `data_dictionary.tsv`: one entry per column of the metadata and annual results files, 1,332 in all. Each entry is the column's name as it is spelled in the data, then what the file says about it, in the file's own words.

The file's fields are `field_name`, `field_location`, `data_type`, `units`, `field_description`, `allowable_enumerations`, `in_full_metadata_file`, `in_basic_metadata_file`.

`field_location` is `metadata` for every column, so the entries do not repeat it.

`in_full_metadata_file` is `true` for every column, so the entries do not repeat it.

An entry gives `allowable_enumerations` only when the file lists some; for every other column the file's value is `n/a`. Enumerations are separated by `|`, as in the file. Columns are grouped by the start of their name: `Columns without a prefix`, `applicability.*`, `calc.emissions.*`, `calc.enduse_group.*`, `calc.percent_savings.*`, `calc.segment.*`, `calc.weighted.*`, `in.*`, `out.co_emissions.*`, `out.district_cooling.*`, `out.district_heating.*`, `out.electricity.*`, `out.emissions.*`, `out.fuel_oil.*`, `out.natural_gas.*`, `out.nox_emissions.*`, `out.params.*`, `out.pm_emissions.*`, `out.propane.*`, `out.qoi.*`, `out.site_energy.*`, `out.so2_emissions.*`, `out.utility_bills.*`.

