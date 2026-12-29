<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | README.md | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md?versionId=oLSaufCSAqtxpODUUXBzboJ7t6b58Bs5 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/README.md | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/README.md | section: Changes to Metadata Columns | lines: 146-271 -->
## Changes to Metadata Columns

The data dictionary, [data_dictionary.tsv](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv), describes every column of this release, with its data type and whether it is in the full and the basic files. The metadata and annual results files have 1,330 columns in the full files (1,347 in 2025 Release 3) and 177 in the basic files (195). The lists below are for the full files; they apply to the [metadata_and_annual_results](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2Fmetadata_and_annual_results%2F) files and the [metadata_and_annual_results_aggregates](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2Fmetadata_and_annual_results_aggregates%2F) files alike, and the basic files are covered under Other Changes. The columns of the timeseries files are the same as in 2025 Release 3.

### Renamed Columns

Six columns have a new name and the same meaning: the unit at the end of the name is now in lower case.

| Name in 2025 Release 3 | Name in 2026 Release 1 |
|---|---|
| `out.params.battery_capacity_kwh..kWh` | `out.params.battery_capacity_kwh..kwh` |
| `out.params.battery_max_charge_kw..kW` | `out.params.battery_max_charge_kw..kw` |
| `out.params.battery_max_discharge_kw..kW` | `out.params.battery_max_discharge_kw..kw` |
| `out.params.pump_total_constant_speed_pump_power_w..W` | `out.params.pump_total_constant_speed_pump_power_w..w` |
| `out.params.pump_total_variable_speed_pump_power_w..W` | `out.params.pump_total_variable_speed_pump_power_w..w` |
| `out.params.pv_system_size..kW` | `out.params.pv_system_size..kw` |

### Replaced Columns

Eight columns for the design efficiency of DX cooling and heating equipment are replaced. The new columns report EER2, SEER2 and HSPF2, which are different rating metrics from EER, SEER and HSPF, so their values cannot be compared with those of the columns they replace. In 2025 Release 3 the six EER and SEER columns held zero for every building in every upgrade.

| Column in 2025 Release 3 | Column in 2026 Release 1 |
|---|---|
| `out.params.dx_cooling_design_eer_135_to_240_kbtuh..eer` | `out.params.dx_cooling_design_eer2_135_to_240_kbtuh..eer2` |
| `out.params.dx_cooling_design_eer_240_to_760_kbtuh..eer` | `out.params.dx_cooling_design_eer2_240_to_760_kbtuh..eer2` |
| `out.params.dx_cooling_design_eer_65_to_135_kbtuh..eer` | `out.params.dx_cooling_design_eer2_65_to_135_kbtuh..eer2` |
| `out.params.dx_cooling_design_eer_760_plus_kbtuh..eer` | `out.params.dx_cooling_design_eer2_760_plus_kbtuh..eer2` |
| `out.params.dx_cooling_design_seer_0_to_30_kbtuh..seer` | `out.params.dx_cooling_design_seer2_0_to_30_kbtuh..seer2` |
| `out.params.dx_cooling_design_seer_30_to_65_kbtuh..seer` | `out.params.dx_cooling_design_seer2_30_to_65_kbtuh..seer2` |
| `out.params.dx_heating_design_hspf_0_to_30_kbtuh..hspf` | `out.params.dx_heating_design_hspf2_0_to_30_kbtuh..hspf2` |
| `out.params.dx_heating_design_hspf_30_to_65_kbtuh..hspf` | `out.params.dx_heating_design_hspf2_30_to_65_kbtuh..hspf2` |

### Removed Columns

These 46 columns of 2025 Release 3 are not in this release. Nothing replaces them. Except for `in.energy_code_followed_during_last_ext_lighting_replacement`, each of them held zero for every building in every upgrade of 2025 Release 3.

```text
in.energy_code_followed_during_last_ext_lighting_replacement
out.district_heating.cooling.energy_savings..kwh
out.district_heating.interior_equipment.energy_savings..kwh
out.fuel_oil.interior_equipment.energy_savings..kwh
out.natural_gas.cooling.energy_savings..kwh
out.other_fuel.total.energy_consumption..kwh
out.propane.interior_equipment.energy_savings..kwh
out.district_heating.cooling.energy_consumption_intensity..kwh_per_ft2
out.district_heating.cooling.energy_savings_intensity..kwh_per_ft2
out.district_heating.interior_equipment.energy_consumption_intensity..kwh_per_ft2
out.district_heating.interior_equipment.energy_savings_intensity..kwh_per_ft2
out.fuel_oil.interior_equipment.energy_consumption_intensity..kwh_per_ft2
out.fuel_oil.interior_equipment.energy_savings_intensity..kwh_per_ft2
out.natural_gas.cooling.energy_consumption_intensity..kwh_per_ft2
out.natural_gas.cooling.energy_savings_intensity..kwh_per_ft2
out.propane.interior_equipment.energy_consumption_intensity..kwh_per_ft2
out.propane.interior_equipment.energy_savings_intensity..kwh_per_ft2
out.emissions.district_cooling.interior_equipment..co2e_kg
out.emissions.district_cooling.water_systems..co2e_kg
out.emissions.district_heating.interior_equipment..co2e_kg
out.emissions.fuel_oil.interior_equipment..co2e_kg
out.emissions.propane.interior_equipment..co2e_kg
calc.enduse_group.district_heating.interior_equipment.energy_consumption..kwh
calc.enduse_group.fuel_oil.interior_equipment.energy_consumption..kwh
calc.enduse_group.propane.interior_equipment.energy_consumption..kwh
calc.percent_savings.district_heating.cooling.energy_consumption..percent
calc.percent_savings.district_heating.interior_equipment.energy_consumption..percent
calc.percent_savings.fuel_oil.interior_equipment.energy_consumption..percent
calc.percent_savings.natural_gas.cooling.energy_consumption..percent
calc.percent_savings.propane.interior_equipment.energy_consumption..percent
calc.weighted.district_heating.cooling.energy_consumption..tbtu
calc.weighted.district_heating.interior_equipment.energy_consumption..tbtu
calc.weighted.enduse_group.district_heating.interior_equipment.energy_consumption..tbtu
calc.weighted.enduse_group.fuel_oil.interior_equipment.emissions..co2e_mmt
calc.weighted.enduse_group.fuel_oil.interior_equipment.energy_consumption..tbtu
calc.weighted.enduse_group.propane.interior_equipment.emissions..co2e_mmt
calc.weighted.enduse_group.propane.interior_equipment.energy_consumption..tbtu
calc.weighted.fuel_oil.interior_equipment.energy_consumption..tbtu
calc.weighted.natural_gas.cooling.energy_consumption..tbtu
calc.weighted.propane.interior_equipment.energy_consumption..tbtu
calc.weighted.savings.district_heating.cooling.energy_consumption..tbtu
calc.weighted.savings.district_heating.interior_equipment.energy_consumption..tbtu
calc.weighted.savings.fuel_oil.interior_equipment.energy_consumption..tbtu
calc.weighted.savings.natural_gas.cooling.energy_consumption..tbtu
calc.weighted.savings.propane.interior_equipment.energy_consumption..tbtu
calc.weighted.utility_bills.electricity_bill_num_bills
```

### Added Columns

These 29 columns are new in this release. Their definitions can be found in [data_dictionary.tsv](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv).

```text
applicability.upgrade_refrigeration
in.refrigeration_technology_level
in.upgrade_measure_id
out.utility_bills.electricity_bill_max_intensity..usd_per_ft2
out.utility_bills.electricity_bill_median_high_intensity..usd_per_ft2
out.utility_bills.electricity_bill_median_low_intensity..usd_per_ft2
out.utility_bills.electricity_bill_min_intensity..usd_per_ft2
out.utility_bills.electricity_bill_savings_mean..usd
out.utility_bills.electricity_bill_savings_state_average..usd
out.utility_bills.electricity_bill_savings_state_average_intensity..usd_per_ft2
out.utility_bills.electricity_bill_state_average..usd
out.utility_bills.electricity_bill_state_average_intensity..usd_per_ft2
out.utility_bills.fuel_oil_bill_savings_state_average..usd
out.utility_bills.fuel_oil_bill_state_average..usd
out.utility_bills.natural_gas_bill_savings_state_average..usd
out.utility_bills.natural_gas_bill_state_average..usd
out.utility_bills.propane_bill_savings_state_average..usd
out.utility_bills.propane_bill_state_average..usd
out.utility_bills.total_bill_mean..usd
out.utility_bills.total_bill_savings_mean..usd
out.params.hprtu_air_loops_replaced
out.params.refrigeration_low_temp_case_defrost_energy..kwh
out.params.refrigeration_low_temp_walkin_defrost_energy..kwh
out.params.refrigeration_med_temp_case_defrost_energy..kwh
out.params.refrigeration_med_temp_walkin_defrost_energy..kwh
calc.percent_savings.utility_bills.electricity_bill_state_average_intensity..percent
calc.percent_savings.weighted.utility_bills.electricity_bill_state_average..percent
calc.weighted.electricity.total.peak_demand..gw
calc.weighted.utility_bills.electricity_bill_savings_state_average..billion_usd
```

### Other Changes

- **Basic files:** nine columns are no longer in the basic files and remain in the full files: `out.params.pump_count_hvac_const_spd`, `out.params.pump_count_hvac_var_spd`, `out.params.pump_count_swh_const_spd`, `out.params.pump_count_swh_var_spd`, `out.params.pump_flow_weighted_avg_motor_efficiency`, `out.params.pump_flow_weighted_avg_motor_efficiency_const_spd`, `out.params.pump_flow_weighted_avg_motor_efficiency_var_spd`, `out.params.pump_total_constant_speed_pump_power_w..w`, `out.params.pump_total_variable_speed_pump_power_w..w`. Otherwise the basic files change as the full files do. Of the columns listed above, they hold four of the renamed ones (the three `out.params.battery_*` columns and `out.params.pv_system_size..kw`) and two of the added ones (`applicability.upgrade_refrigeration` and `in.upgrade_measure_id`), and they held 11 of the removed ones.
- **Data types:** 74 columns that held integers now hold floating point numbers (26 `out.utility_bills.*` columns, 47 `out.params.*` columns and `in.airtightness..m3_per_m2_h`), and the six kitchen equipment count columns (`out.params.num_broilers`, `out.params.num_fryers`, `out.params.num_griddles`, `out.params.num_ovens`, `out.params.num_ranges`, `out.params.num_steamers`) hold numbers instead of text.

