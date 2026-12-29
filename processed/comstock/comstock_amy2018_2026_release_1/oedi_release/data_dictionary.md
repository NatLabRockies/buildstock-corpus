<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | data_dictionary.tsv | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv?versionId=Iy0ct1p01D4WpoKcRDP3A55Xt12GG282 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Data dictionary (data_dictionary.tsv) of 2026/comstock_amy2018_release_1

The data dictionary published with this release on the OEDI data lake, `data_dictionary.tsv`: one entry per column of the metadata and annual results files, 1,332 in all. Each entry is the column's name as it is spelled in the data, then what the file says about it, in the file's own words.

The file's fields are `field_name`, `field_location`, `data_type`, `units`, `field_description`, `allowable_enumerations`, `in_full_metadata_file`, `in_basic_metadata_file`.

`field_location` is `metadata` for every column, so the entries do not repeat it.

`in_full_metadata_file` is `true` for every column, so the entries do not repeat it.

An entry gives `allowable_enumerations` only when the file lists some; for every other column the file's value is `n/a`. Enumerations are separated by `|`, as in the file. Columns are grouped by the start of their name: `Columns without a prefix`, `applicability.*`, `calc.emissions.*`, `calc.enduse_group.*`, `calc.percent_savings.*`, `calc.segment.*`, `calc.weighted.*`, `in.*`, `out.co_emissions.*`, `out.district_cooling.*`, `out.district_heating.*`, `out.electricity.*`, `out.emissions.*`, `out.fuel_oil.*`, `out.natural_gas.*`, `out.nox_emissions.*`, `out.params.*`, `out.pm_emissions.*`, `out.propane.*`, `out.qoi.*`, `out.site_energy.*`, `out.so2_emissions.*`, `out.utility_bills.*`.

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

## applicability.*

39 columns whose name starts with `applicability.`.

`applicability.add_console_gshp` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure add_console_gshp was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.add_heat_pump_rtu` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure add_heat_pump_rtu was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0004, hvac_0005, hvac_0011, hvac_0013, hvac_0018, hvac_0019, hvac_0020, hvac_0021, hvac_0023, hvac_0025, hvac_0032, hvac_0033, hvac_0034.

`applicability.add_packaged_gshp` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure add_packaged_gshp was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.adjust_thermostat_setpoint_by_degrees_for_peak_hours` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure adjust_thermostat_setpoint_by_degrees_for_peak_hours was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.advanced_rtu_control` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure advanced_rtu_control was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0014.

`applicability.condensing_boilers` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure condensing_boilers was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.demand_flexibility_thermostat_and_lighting_control_for_load_shedding` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure demand_flexibility_thermostat_and_lighting_control_for_load_shedding was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.demand_flexibility_thermostat_control_load_shift` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure demand_flexibility_thermostat_control_load_shift was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.electric_resistance_boilers` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure electric_resistance_boilers was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.electrify_kitchen_equipment` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure electrify_kitchen_equipment was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.env_new_aedg_windows` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure env_new_aedg_windows was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: env_0005.

`applicability.env_window_film` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure env_window_film was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: env_0004.

`applicability.exterior_wall_insulation` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure exterior_wall_insulation was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: env_0001.

`applicability.fan_static_pressure_reset` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure fan_static_pressure_reset was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0031.

`applicability.hvac_dcv` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure hvac_dcv was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0007.

`applicability.hvac_doas_hp_minisplits` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure hvac_doas_hp_minisplits was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0003.

`applicability.hvac_exhaust_air_energy_or_heat_recovery` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure hvac_exhaust_air_energy_or_heat_recovery was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0008.

`applicability.hvac_vrf_hr_doas` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure hvac_vrf_hr_doas was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0006, hvac_0010.

`applicability.hvaceconomizer` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure hvaceconomizer was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.light_led` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure light_led was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: ltg_0001.

`applicability.lighting_controls` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure lighting_controls was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: ltg_0002.

`applicability.multispeed_minimum_flow` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure multispeed_minimum_flow was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.precooling` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure precooling was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.preheating` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure preheating was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.reduce_epd_by_percentage_for_peak_hours` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure reduce_epd_by_percentage_for_peak_hours was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.reduce_lpd_by_percentage_for_peak_hours` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure reduce_lpd_by_percentage_for_peak_hours was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.replace_boiler_and_chiller_with_hydronic_gshp` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure replace_boiler_and_chiller_with_hydronic_gshp was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.replace_boiler_by_heatpump` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure replace_boiler_by_heatpump was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0001, hvac_0002.

`applicability.roof_insulation_aedg` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure roof_insulation_aedg was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.secondary_windows` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure secondary_windows was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: env_0003.

`applicability.set_envelope_to_current_code` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure set_envelope_to_current_code was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.unoccupied_oa_controls` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure unoccupied_oa_controls was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0012.

`applicability.upgrade_add_pvwatts` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_add_pvwatts was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: gen_0001, gen_0002.

`applicability.upgrade_add_thermostat_setback` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_add_thermostat_setback was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0030.

`applicability.upgrade_hvac_chiller` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_hvac_chiller was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0024.

`applicability.upgrade_hvac_enable_ideal_air_loads` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_hvac_enable_ideal_air_loads was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0022.

`applicability.upgrade_hvac_pump` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_hvac_pump was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure. Measure IDs in measure_name_crosswalk.csv that run it: hvac_0029.

`applicability.upgrade_hvac_rtu_adv` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_hvac_rtu_adv was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

`applicability.upgrade_refrigeration` (data type: boolean; units: n/a; in_basic_metadata_file: true): Specifies if the measure upgrade_refrigeration was applicable to the model in the upgrade that was run. False in the baseline and when the upgrade does not run this measure.

## calc.emissions.*

2 columns whose name starts with `calc.emissions.`.

`calc.emissions.total_with_cambium_mid_case_15y..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from all energy consumption using Cambium 2022 lrmer_mid_case_30 levelized over 15 years starting in 2025 for electricity emissions

`calc.emissions.total_with_egrid..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from all energy consumption using egrid 2021 for electricity emissions

## calc.enduse_group.*

22 columns whose name starts with `calc.enduse_group.`.

`calc.enduse_group.district_cooling.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): District cooling energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.district_heating.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): District heating energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.district_heating.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): District heating energy consumption for the water_systems end use

`calc.enduse_group.electricity.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electricity energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.electricity.interior_equipment.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electricity energy consumption for the interior_equipment end use

`calc.enduse_group.electricity.lighting.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electricity energy consumption for the interior_lighting and exterior_lighting end uses

`calc.enduse_group.electricity.refrigeration.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electricity energy consumption for the refrigeration end use

`calc.enduse_group.electricity.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electricity energy consumption for the water_systems end use

`calc.enduse_group.fuel_oil.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Fuel oil energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.fuel_oil.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Fuel oil energy consumption for the water_systems end use

`calc.enduse_group.natural_gas.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Natural gas energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.natural_gas.interior_equipment.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Natural gas energy consumption for the interior_equipment end use

`calc.enduse_group.natural_gas.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Natural gas energy consumption for the water_systems end use

`calc.enduse_group.propane.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Propane energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.propane.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Propane energy consumption for the water_systems end use

`calc.enduse_group.site_energy.cooling.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for the cooling end use

`calc.enduse_group.site_energy.heating.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for the heating end use

`calc.enduse_group.site_energy.hvac.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.enduse_group.site_energy.interior_equipment.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for the interior_equipment end use

`calc.enduse_group.site_energy.lighting.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for the interior_lighting and exterior_lighting end uses

`calc.enduse_group.site_energy.refrigeration.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for the refrigeration end use

`calc.enduse_group.site_energy.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total energy consumption for the water_systems end use

## calc.percent_savings.*

82 columns whose name starts with `calc.percent_savings.`.

`calc.percent_savings.district_cooling.cooling.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in district cooling energy for the cooling end use

`calc.percent_savings.district_cooling.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in district cooling energy for the total end use

`calc.percent_savings.district_heating.heating.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in district heating energy for the heating end use

`calc.percent_savings.district_heating.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in district heating energy for the total end use

`calc.percent_savings.district_heating.water_systems.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in district heating energy for the water systems end use

`calc.percent_savings.electricity.cooling.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the cooling end use

`calc.percent_savings.electricity.exterior_lighting.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the exterior lighting end use

`calc.percent_savings.electricity.fans.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the fans end use

`calc.percent_savings.electricity.heat_recovery.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the heat recovery end use

`calc.percent_savings.electricity.heat_rejection.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the heat rejection end use

`calc.percent_savings.electricity.heating.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the heating end use

`calc.percent_savings.electricity.interior_equipment.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the interior equipment end use

`calc.percent_savings.electricity.interior_lighting.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the interior lighting end use

`calc.percent_savings.electricity.net.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent energy savings in electricity energy for net electricity site electricity. Negative consumption indicates net generation.

`calc.percent_savings.electricity.pumps.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the pumps end use

`calc.percent_savings.electricity.purchased.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent energy savings in purchased electricity energy.

`calc.percent_savings.electricity.pv.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent energy savings in electricity energy for PV end use. Negative consumption indicates generation for PV.

`calc.percent_savings.electricity.refrigeration.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the refrigeration end use

`calc.percent_savings.electricity.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the total end use

`calc.percent_savings.electricity.water_systems.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in electricity energy for the water systems end use

`calc.percent_savings.fuel_oil.heating.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in fuel oil energy for the heating end use

`calc.percent_savings.fuel_oil.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in fuel oil energy for the total end use

`calc.percent_savings.fuel_oil.water_systems.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in fuel oil energy for the water systems end use

`calc.percent_savings.natural_gas.heating.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in natural gas energy for the heating end use

`calc.percent_savings.natural_gas.interior_equipment.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in natural gas energy for the interior equipment end use

`calc.percent_savings.natural_gas.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in natural gas energy for the total end use

`calc.percent_savings.natural_gas.water_systems.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in natural gas energy for the water systems end use

`calc.percent_savings.propane.heating.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in propane energy for the heating end use

`calc.percent_savings.propane.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in propane energy for the total end use

`calc.percent_savings.propane.water_systems.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: false): Fractional savings in propane energy for the water systems end use

`calc.percent_savings.qoi.mean_daily_peak_apr..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during April

`calc.percent_savings.qoi.mean_daily_peak_aug..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during August

`calc.percent_savings.qoi.mean_daily_peak_dec..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during December

`calc.percent_savings.qoi.mean_daily_peak_feb..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during February

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_apr..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in April

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_aug..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in August

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_dec..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in December

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_feb..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in February

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_jan..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in January

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_jul..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in July

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_jun..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in June

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_mar..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in March

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_may..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in May

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_nov..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in November

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_oct..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in October

`calc.percent_savings.qoi.mean_daily_peak_grid_peak_sep..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak in September

`calc.percent_savings.qoi.mean_daily_peak_grid_window_apr..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in April

`calc.percent_savings.qoi.mean_daily_peak_grid_window_aug..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in August

`calc.percent_savings.qoi.mean_daily_peak_grid_window_dec..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in December

`calc.percent_savings.qoi.mean_daily_peak_grid_window_feb..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in February

`calc.percent_savings.qoi.mean_daily_peak_grid_window_jan..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in January

`calc.percent_savings.qoi.mean_daily_peak_grid_window_jul..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in July

`calc.percent_savings.qoi.mean_daily_peak_grid_window_jun..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in June

`calc.percent_savings.qoi.mean_daily_peak_grid_window_mar..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in March

`calc.percent_savings.qoi.mean_daily_peak_grid_window_may..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in May

`calc.percent_savings.qoi.mean_daily_peak_grid_window_nov..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in November

`calc.percent_savings.qoi.mean_daily_peak_grid_window_oct..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in October

`calc.percent_savings.qoi.mean_daily_peak_grid_window_sep..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during grid peak window in September

`calc.percent_savings.qoi.mean_daily_peak_jan..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during January

`calc.percent_savings.qoi.mean_daily_peak_jul..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during July

`calc.percent_savings.qoi.mean_daily_peak_jun..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during June

`calc.percent_savings.qoi.mean_daily_peak_mar..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during March

`calc.percent_savings.qoi.mean_daily_peak_may..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during May

`calc.percent_savings.qoi.mean_daily_peak_nov..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during November

`calc.percent_savings.qoi.mean_daily_peak_oct..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during October

`calc.percent_savings.qoi.mean_daily_peak_sep..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of mean hourly daily electric load peak during September

`calc.percent_savings.site_energy.net.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: true): Fractional savings in net total energy

`calc.percent_savings.site_energy.total.energy_consumption..percent` (data type: float; units: percent; in_basic_metadata_file: true): Fractional savings in total energy

`calc.percent_savings.utility_bills.electricity_bill_mean_intensity..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted electricity bill intensity for the mean applicable rate bill for the model

`calc.percent_savings.utility_bills.electricity_bill_state_average_intensity..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted electricity bill intensity for the state average electricity rate bill for the model

`calc.percent_savings.utility_bills.fuel_oil_bill_state_average_intensity..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted fuel oil bill intensity for the state average fuel oil rate bill for the model

`calc.percent_savings.utility_bills.natural_gas_bill_state_average_intensity..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted natural gas bill intensity for the state average natural gas rate bill for the model

`calc.percent_savings.utility_bills.propane_bill_state_average_intensity..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted propane bill intensity for the state average propane rate bill for the model

`calc.percent_savings.utility_bills.total_bill_mean_intensity..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted total utility bill intensity using mean electricity bill.

`calc.percent_savings.weighted.utility_bills.electricity_bill_max..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted electricity bill for the maximum applicable rate bill for the model

`calc.percent_savings.weighted.utility_bills.electricity_bill_mean..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted electricity bill for the mean applicable rate bill for the model

`calc.percent_savings.weighted.utility_bills.electricity_bill_min..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted electricity bill for the minimum applicable rate bill for the model

`calc.percent_savings.weighted.utility_bills.electricity_bill_state_average..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted electricity bill for the state average electricity rate bill for the model

`calc.percent_savings.weighted.utility_bills.fuel_oil_bill_state_average..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted fuel oil bill for the state average fuel oil rate bill for the model

`calc.percent_savings.weighted.utility_bills.natural_gas_bill_state_average..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted natural gas bill for the state average natural gas rate bill for the model

`calc.percent_savings.weighted.utility_bills.propane_bill_state_average..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted propane bill for the state average propane rate bill for the model

`calc.percent_savings.weighted.utility_bills.total_bill_mean..percent` (data type: float; units: percent; in_basic_metadata_file: false): Percent savings of weighted total utility bill using mean electricity bill.

## calc.segment.*

1 column whose name starts with `calc.segment.`.

`calc.segment` (data type: string; units: n/a; in_basic_metadata_file: true): A building categorization based on common characteristics instead of traditional building type
Allowable enumerations: `A: Non Food-Service Buildings with Small Packaged Units|B: Food-Service Buildings with Small Packaged Units|C: Strip Malls with some Food-Service with Small Packaged Units|D: Buildings with Hydronically Heated Multizone Systems|E: Lodging with Zone-by-Zone Systems|F: Buildings with Electric Resistance Multizone Systems|G: Buildings with Furnace-Based Multizone Systems|H: Buildings with Residential Style Central Systems|I: Non-Lodging Buildings with Zone-by-Zone Systems`

## calc.weighted.*

173 columns whose name starts with `calc.weighted.`.

`calc.weighted.district_cooling.cooling.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total weighted consumption of district cooling energy for the cooling end use

`calc.weighted.district_cooling.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of district cooling energy for all end uses

`calc.weighted.district_heating.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of district heating energy for the heating end use

`calc.weighted.district_heating.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of district heating energy for all end uses

`calc.weighted.district_heating.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of district heating energy for the water systems end use

`calc.weighted.electricity.cooling.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the cooling end use

`calc.weighted.electricity.exterior_lighting.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the exterior lighting end use

`calc.weighted.electricity.fans.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the fans end use

`calc.weighted.electricity.heat_recovery.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the heat recovery end use

`calc.weighted.electricity.heat_rejection.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the heat rejection end use

`calc.weighted.electricity.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the heating end use

`calc.weighted.electricity.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the interior equipment end use

`calc.weighted.electricity.interior_lighting.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the interior lighting end use

`calc.weighted.electricity.net.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for net site electricity. Negative consumption indicates net generation.

`calc.weighted.electricity.pumps.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the pumps end use

`calc.weighted.electricity.purchased.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of purchased electricity energy.

`calc.weighted.electricity.pv.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the PV end use. Negative consumption indicates generation.

`calc.weighted.electricity.refrigeration.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the refrigeration end use

`calc.weighted.electricity.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of electricity energy for all end uses

`calc.weighted.electricity.total.peak_demand..gw` (data type: float; units: gw; in_basic_metadata_file: false): Stock total of building annual peak electric demand (sum of individual building peaks, not a coincident peak)

`calc.weighted.electricity.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of electricity energy for the water systems end use

`calc.weighted.emissions.district_cooling..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from district cooling

`calc.weighted.emissions.district_heating..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from district heating

`calc.weighted.emissions.electricity.egrid_2021_subregion..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from electricity using eGRID 2021 subregion emissions intensity

`calc.weighted.emissions.electricity.lrmer_high_re_cost_15_2023_start..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: false): Stock total annual greenhouse gas emissions from electricity using Cambium 2022 lrmer_high_re_cost_15 levelized over 15 years starting in 2023 lrmer_mid_case_15_2023_start

`calc.weighted.emissions.electricity.lrmer_low_re_cost_15_2023_start..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: false): Stock total annual greenhouse gas emissions from electricity using Cambium 2022 lrmer_low_re_cost_15 levelized over 25 years starting in 2025

`calc.weighted.emissions.fuel_oil..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from fuel oil use

`calc.weighted.emissions.natural_gas..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from natural gas use

`calc.weighted.emissions.propane..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from propane use

`calc.weighted.emissions.total_with_cambium_mid_case_15y..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from all energy consumption using Cambium 2022 lrmer_mid_case_30 levelized over 15 years starting in 2025 for electricity emissions

`calc.weighted.emissions.total_with_egrid..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from all energy consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.district_cooling.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total district cooling energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.district_heating.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total district heating energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.district_heating.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total district heating energy consumption for the water_systems end use

`calc.weighted.enduse_group.electricity.hvac.emissions.egrid_2021_subregion..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from HVAC enduse group electricity consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.electricity.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total electricity energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.electricity.interior_equipment.emissions.egrid_2021_subregion..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from interior_equipment enduse group electricity consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.electricity.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total electricity energy consumption for the interior_equipment end use

`calc.weighted.enduse_group.electricity.lighting.emissions.egrid_2021_subregion..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from lighting enduse group electricity consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.electricity.lighting.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total electricity energy consumption for the interior_lighting and exterior_lighting end uses

`calc.weighted.enduse_group.electricity.refrigeration.emissions.egrid_2021_subregion..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions refrigeration enduse group electricity consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.electricity.refrigeration.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total electricity energy consumption for the refrigeration end use

`calc.weighted.enduse_group.electricity.water_systems.emissions.egrid_2021_subregion..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from water_systems enduse group electricity consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.electricity.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total electricity energy consumption for the water_systems end use

`calc.weighted.enduse_group.fuel_oil.hvac.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from HVAC enduse group fuel oil consumption

`calc.weighted.enduse_group.fuel_oil.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total fuel oil energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.fuel_oil.water_systems.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from water_systems enduse group fuel oil consumption

`calc.weighted.enduse_group.fuel_oil.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total fuel oil energy consumption for the water_systems end use

`calc.weighted.enduse_group.natural_gas.hvac.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from HVAC enduse group natural gas consumption

`calc.weighted.enduse_group.natural_gas.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total natural gas energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.natural_gas.interior_equipment.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from interior_equipment enduse group natural gas consumption

`calc.weighted.enduse_group.natural_gas.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total natural gas energy consumption for the interior_equipment end use

`calc.weighted.enduse_group.natural_gas.water_systems.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from water_systems enduse group natural gas consumption

`calc.weighted.enduse_group.natural_gas.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total natural gas energy consumption for the water_systems end use

`calc.weighted.enduse_group.propane.hvac.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from HVAC enduse group propane consumption

`calc.weighted.enduse_group.propane.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total propane energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.propane.water_systems.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from water_systems enduse group propane consumption

`calc.weighted.enduse_group.propane.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total propane energy consumption for the water_systems end use

`calc.weighted.enduse_group.site_energy.hvac.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from HVAC enduse group energy consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.site_energy.hvac.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total energy consumption for all HVAC end uses including cooling, fans, heat_recovery, heat_rejection, heating, humidification, and pumps

`calc.weighted.enduse_group.site_energy.interior_equipment.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from interior_equipment enduse group energy consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.site_energy.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total energy consumption for the interior_equipment end use

`calc.weighted.enduse_group.site_energy.lighting.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from lighting enduse group energy consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.site_energy.lighting.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total energy consumption for the interior_lighting and exterior_lighting end uses

`calc.weighted.enduse_group.site_energy.refrigeration.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions refrigeration enduse group energy consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.site_energy.refrigeration.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total energy consumption for the refrigeration end use

`calc.weighted.enduse_group.site_energy.water_systems.emissions..co2e_mmt` (data type: float; units: co2e_mmt; in_basic_metadata_file: true): Stock total annual greenhouse gas emissions from water_systems enduse group energy consumption using egrid 2021 for electricity emissions

`calc.weighted.enduse_group.site_energy.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stck total energy consumption for the water_systems end use

`calc.weighted.fuel_oil.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of fuel oil energy for the heating end use

`calc.weighted.fuel_oil.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of fuel oil energy for all end uses

`calc.weighted.fuel_oil.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of fuel oil energy for the water systems end use

`calc.weighted.natural_gas.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of natural gas energy for the heating end use

`calc.weighted.natural_gas.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of natural gas energy for the interior equipment end use

`calc.weighted.natural_gas.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of natural gas energy for all end uses

`calc.weighted.natural_gas.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of natural gas energy for the water systems end use

`calc.weighted.propane.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of propane energy for the heating end use

`calc.weighted.propane.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of propane energy for all end uses

`calc.weighted.propane.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total consumption of propane energy for the water systems end use

`calc.weighted.savings.district_cooling.cooling.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: false): Stock total savings of district cooling energy for the cooling end use

`calc.weighted.savings.district_cooling.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of district cooling energy for the total end use

`calc.weighted.savings.district_heating.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of district heating energy for the heating end use

`calc.weighted.savings.district_heating.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of district heating energy for the total end use

`calc.weighted.savings.district_heating.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of district heating energy for the water systems end use

`calc.weighted.savings.electricity.cooling.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the cooling end use

`calc.weighted.savings.electricity.exterior_lighting.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the exterior lighting end use

`calc.weighted.savings.electricity.fans.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the fans end use

`calc.weighted.savings.electricity.heat_recovery.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the heat recovery end use

`calc.weighted.savings.electricity.heat_rejection.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the heat rejection end use

`calc.weighted.savings.electricity.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the heating end use

`calc.weighted.savings.electricity.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the interior equipment end use

`calc.weighted.savings.electricity.interior_lighting.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the interior lighting end use

`calc.weighted.savings.electricity.net.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of net site electricity. Negative consumption value indicates net generation.

`calc.weighted.savings.electricity.pumps.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the pumps end use

`calc.weighted.savings.electricity.purchased.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of purchased site electricity.

`calc.weighted.savings.electricity.pv.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the PV end use. Negative consumption value indicates savings.

`calc.weighted.savings.electricity.refrigeration.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the refrigeration end use

`calc.weighted.savings.electricity.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the total end use

`calc.weighted.savings.electricity.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of electricity energy for the water systems end use

`calc.weighted.savings.fuel_oil.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of fuel oil energy for the heating end use

`calc.weighted.savings.fuel_oil.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of fuel oil energy for the total end use

`calc.weighted.savings.fuel_oil.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of fuel oil energy for the water systems end use

`calc.weighted.savings.natural_gas.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of natural gas energy for the heating end use

`calc.weighted.savings.natural_gas.interior_equipment.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of natural gas energy for the interior equipment end use

`calc.weighted.savings.natural_gas.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of natural gas energy for the total end use

`calc.weighted.savings.natural_gas.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of natural gas energy for the water systems end use

`calc.weighted.savings.propane.heating.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of propane energy for the heating end use

`calc.weighted.savings.propane.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of propane energy for the total end use

`calc.weighted.savings.propane.water_systems.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of propane energy for the water systems end use

`calc.weighted.savings.site_energy.net.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock net savings of site energy for all end uses

`calc.weighted.savings.site_energy.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total savings of site energy for all end uses

`calc.weighted.site_energy.net.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock net consumption of energy for all end uses

`calc.weighted.site_energy.total.energy_consumption..tbtu` (data type: float; units: tbtu; in_basic_metadata_file: true): Stock total consumption of energy for all end uses

`calc.weighted.sqft..ft2` (data type: float; units: ft2; in_basic_metadata_file: true): The floor area that this model represents in the U.S. building stock. Summing across all models should match CBECS totals by building type.

`calc.weighted.utility_bills.electricity_bill_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted maximum utility bill result for applicable utility rates. If no utility ID or applicable rates found this is same as weighted state average rate bill.

`calc.weighted.utility_bills.electricity_bill_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted mean utility bill result for applicable utility rates. If no utility ID or applicable rates found this is same as weighted state average rate bill.

`calc.weighted.utility_bills.electricity_bill_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. If no utility ID or applicable rates found this is same as state average rate bill.

`calc.weighted.utility_bills.electricity_bill_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. If no utility ID or applicable rates found this is same as state average rate bill.

`calc.weighted.utility_bills.electricity_bill_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted minimum utility bill result for applicable utility rates. If no utility ID or applicable rates found this is same as weighted state average rate bill.

`calc.weighted.utility_bills.electricity_bill_savings_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the maximum applicable-rate electricity total bill versus the baseline

`calc.weighted.utility_bills.electricity_bill_savings_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the mean applicable-rate electricity total bill versus the baseline

`calc.weighted.utility_bills.electricity_bill_savings_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the upper median applicable-rate electricity total bill versus the baseline

`calc.weighted.utility_bills.electricity_bill_savings_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the lower median applicable-rate electricity total bill versus the baseline

`calc.weighted.utility_bills.electricity_bill_savings_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the minimum applicable-rate electricity total bill versus the baseline

`calc.weighted.utility_bills.electricity_bill_savings_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the electricity bill at the state average rate

`calc.weighted.utility_bills.electricity_bill_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted electricity bill using state average electricity rate

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted maximum utility bill result for applicable utility rates. Demand charge cost only.

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted mean utility bill result for applicable utility rates. Demand charge cost only.

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. Demand charge cost only.

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. Demand charge cost only.

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted minimum utility bill result for applicable utility rates. Demand charge cost only.

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_savings_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the maximum applicable-rate electricity flat demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_savings_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the mean applicable-rate electricity flat demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_savings_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the upper median applicable-rate electricity flat demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_savings_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the lower median applicable-rate electricity flat demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_flat_bill_savings_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the minimum applicable-rate electricity flat demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted maximum utility bill result for applicable utility rates. TOU rate charge only.

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted mean utility bill result for applicable utility rates. TOU rate charge only.

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. TOU rate charge only.

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. TOU rate charge only.

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted minimum utility bill result for applicable utility rates. TOU rate charge only.

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_savings_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the maximum applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_savings_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the mean applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_savings_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the upper median applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_savings_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the lower median applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_demandcharge_tou_bill_savings_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the minimum applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_energycharge_bill_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted maximum utility bill result for applicable utility rates. Energy charge cost only.

`calc.weighted.utility_bills.electricity_energycharge_bill_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted mean utility bill result for applicable utility rates. Energy charge cost only.

`calc.weighted.utility_bills.electricity_energycharge_bill_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. Energy charge cost only.

`calc.weighted.utility_bills.electricity_energycharge_bill_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. Energy charge cost only.

`calc.weighted.utility_bills.electricity_energycharge_bill_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted minimum utility bill result for applicable utility rates. Energy charge cost only.

`calc.weighted.utility_bills.electricity_energycharge_bill_savings_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the maximum applicable-rate electricity energy charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_energycharge_bill_savings_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the mean applicable-rate electricity energy charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_energycharge_bill_savings_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the upper median applicable-rate electricity energy charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_energycharge_bill_savings_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the lower median applicable-rate electricity energy charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_energycharge_bill_savings_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the minimum applicable-rate electricity energy charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_fixedcharge_bill_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted maximum utility bill result for applicable utility rates. Energy charge cost only.

`calc.weighted.utility_bills.electricity_fixedcharge_bill_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted mean utility bill result for applicable utility rates. Energy charge cost only.

`calc.weighted.utility_bills.electricity_fixedcharge_bill_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. Energy charge cost only.

`calc.weighted.utility_bills.electricity_fixedcharge_bill_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. Energy charge cost only.

`calc.weighted.utility_bills.electricity_fixedcharge_bill_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted minimum utility bill result for applicable utility rates. Energy charge cost only.

`calc.weighted.utility_bills.electricity_fixedcharge_bill_savings_max..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the maximum applicable-rate electricity fixed charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_fixedcharge_bill_savings_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the mean applicable-rate electricity fixed charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_fixedcharge_bill_savings_median_high..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the upper median applicable-rate electricity fixed charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_fixedcharge_bill_savings_median_low..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the lower median applicable-rate electricity fixed charge portion of the bill versus the baseline

`calc.weighted.utility_bills.electricity_fixedcharge_bill_savings_min..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the minimum applicable-rate electricity fixed charge portion of the bill versus the baseline

`calc.weighted.utility_bills.fuel_oil_bill_savings_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the fuel oil bill at the state average rate versus the baseline

`calc.weighted.utility_bills.fuel_oil_bill_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted fuel oil bill using state average fuel oil rate

`calc.weighted.utility_bills.natural_gas_bill_savings_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the natural gas bill at the state average rate versus the baseline

`calc.weighted.utility_bills.natural_gas_bill_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted natural gas bill using state average natural gas rate

`calc.weighted.utility_bills.propane_bill_savings_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Stock total savings in the propane bill at the state average rate versus the baseline

`calc.weighted.utility_bills.propane_bill_state_average..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Weighted propane bill using state average propane rate

`calc.weighted.utility_bills.total_bill_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: true): Weighted total of utility bills for all fuels, using mean electricity bill.

`calc.weighted.utility_bills.total_bill_savings_mean..billion_usd` (data type: float; units: billion_usd; in_basic_metadata_file: false): Utility bill savings for all fuels in 2022 usd, using mean electricity bill.

## in.*

88 columns whose name starts with `in.`.

`in.airtightness..m3_per_m2_h` (data type: float; units: m3_per_m2_h; in_basic_metadata_file: false): 6-sided air leakage rate at 75 Pa

`in.as_simulated_ashrae_iecc_climate_zone_2006` (data type: string; units: n/a; in_basic_metadata_file: true): ASHRAE Standard 169 - 2006 Climate Zone
Allowable enumerations: `1A|2A|2B|3A|3B|3C|4A|4B|4C|5A|5B|6A|6B|7|7A|7B|8`

`in.as_simulated_census_division_name` (data type: string; units: n/a; in_basic_metadata_file: false): Census division name
Allowable enumerations: `East North Central|East South Central|Middle Atlantic|Mountain|New England|Pacific|South Atlantic|West North Central|West South Central`

`in.as_simulated_nhgis_county_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): County identifier for where the model was simulated, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G0100010|G0100030|G0100150|G0100190|G0100210|G0100250|G0100310|G0100330|G0100370|G0100410|...too many to list`

`in.as_simulated_nhgis_puma_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): Census PUMA identifier for where the model was simulated, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G01000100|G01000200|G01000301|G01000302|G01000400|G01000500|G01000600|G01000700|G01000900|G01001000|...too many to list`

`in.as_simulated_nhgis_state_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: false): State identifier where the model was simulated, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G010|G020|G040|G050|G060|G080|G090|G100|G110|G120|...too many to list`

`in.as_simulated_nhgis_tract_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): Census tract identifier for where the model was simulated, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G0100010020200|G0100010020400|G0100010021000|G0100030010400|G0100030010701|G0100030010705|G0100030010706|G0100030010708|G0100030010710|G0100030010905|...too many to list`

`in.as_simulated_state_name` (data type: string; units: n/a; in_basic_metadata_file: true): Full name of state where the model was simulated
Allowable enumerations: `Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|District of Columbia|Florida|...too many to list`

`in.as_simulated_weather_file_2018` (data type: string; units: n/a; in_basic_metadata_file: false): Weather file used for the 2018 AMY simulations based on where the model was simulated
Allowable enumerations: `NotApplicable|USA_AK_Cape.Newenham.Afs.703050_2018.epw|USA_AK_Iliamna.Iliamna.Air.703400_2018.epw|USA_AK_Ketchikan.Intl.703950_2018.epw|USA_AK_Kodiak.703500_2018.epw|USA_AK_Seward.702770_2018.epw|USA_AK_Sitka.703710_2018.epw|USA_AL_Anniston.Metropolit.722287_2018.epw|USA_AL_Birmingham.722300_2018.epw|USA_AL_Birmingham.Muni.722280_2018.epw|...too many to list`

`in.as_simulated_weather_file_tmy3` (data type: string; units: n/a; in_basic_metadata_file: false): Weather file used for the TMY3 simulations based on where the model was simulated
Allowable enumerations: `Aberdeen_Regional_Arpt|Abilene_Regional_Ap_Ut|Abington|Adirondack_Rgnl|Ainsworth_Municipal|Aitkin_Ndb_Awos|Akron_Akron_Canton_Reg_Ap|Akron_Washington_Co_Ap|Alamosa_San_Luis_Valley_Rgnl|Albany_County_Ap|...too many to list`

`in.ashrae_iecc_climate_zone_2006` (data type: string; units: n/a; in_basic_metadata_file: true): ASHRAE Standard 169 - 2006 Climate Zone
Allowable enumerations: `1A|2A|2B|3A|3B|3C|4A|4B|4C|5A|5B|6A|6B|7|7A|7B|8`

`in.aspect_ratio` (data type: string; units: n/a; in_basic_metadata_file: false): Aspect ratio of building geometry which is the ratio of North/South Facade Length Relative to East/West Facade Length

`in.building_america_climate_zone` (data type: string; units: n/a; in_basic_metadata_file: true): DOE Building America climate zone
Allowable enumerations: `Marine|Mixed-Dry|Cold|Mixed-Humid|Subarctic|Hot-Humid|Hot-Dry|Very Cold`

`in.building_subtype` (data type: string; units: n/a; in_basic_metadata_file: true): Building subtype of model
Allowable enumerations: `NA|largeoffice_datacenter|largeoffice_nodatacenter|mediumoffice_datacenter|mediumoffice_nodatacenter|strip_mall_restaurant0|strip_mall_restaurant10|strip_mall_restaurant20|strip_mall_restaurant30|strip_mall_restaurant40`

`in.cambium_grid_region` (data type: string; units: n/a; in_basic_metadata_file: false): Specifies Cambium grid region
Allowable enumerations: `AKMS|HIMS|RMPAc|CAMXc|SPSOc|ERCTc|SPNOc|MROWc|NWPPc|SRTVc|RFCMc|RFCEc|RFCWc|AKGD|SRMVc|SRSOc|SRMWc|NEWEc|NYSTc|HIOA|SRVCc|MROEc|FRCCc|AZNMc`

`in.cec_climate_zone` (data type: string; units: n/a; in_basic_metadata_file: false): Specifies the California Energy Commission climate zone. Only applicable inside California.
Allowable enumerations: `CEC3|CEC7|CEC13|CEC6|CEC2|CEC8|CEC4|CEC5|CEC9|CEC10|CEC16|CEC1|CEC12|CEC14|NotApplicable|CEC11|CEC15`

`in.cejst_is_disadvantaged` (data type: boolean; units: n/a; in_basic_metadata_file: false): Whether the building's census tract is identified as a disadvantaged community in the EPA CEJST tool. See CEJST documentation for more details.

`in.census_division_name` (data type: string; units: n/a; in_basic_metadata_file: false): Census division name
Allowable enumerations: `East North Central|East South Central|Middle Atlantic|Mountain|New England|Pacific|South Atlantic|West North Central|West South Central`

`in.census_region_name` (data type: string; units: n/a; in_basic_metadata_file: false): Census region name
Allowable enumerations: `Midwest|Northeast|South|West`

`in.cluster_id` (data type: integer; units: n/a; in_basic_metadata_file: true): The identifier for the geographic cluster ComStock uses to group together areas with similar building stocks

`in.cluster_name` (data type: string; units: n/a; in_basic_metadata_file: true): The name for the geographic cluster ComStock uses to group together areas with similar building stocks
Allowable enumerations: `Counties in North Carolina and South Carolina|Rural Upper Michigan, Door and Marinette Counties|the Chicago to Green Bay and Madison Area|the Texas Border Area|Indianapolis-St. Louis-Springfield-Peoria|Eastern Counties in South Carolina and Georgia|Rural Counties in the Southwest|the Greater New York City Area|Carson City, Storey and Washoe County|Rural Southern Arizona|...too many to list`

`in.comstock_building_type` (data type: string; units: n/a; in_basic_metadata_file: true): Primary building type of model
Allowable enumerations: `FullServiceRestaurant|Grocery|Hospital|LargeHotel|LargeOffice|MediumOffice|Outpatient|PrimarySchool|QuickServiceRestaurant|RetailStandalone|RetailStripmall|SecondarySchool|SmallHotel|SmallOffice|Warehouse`

`in.comstock_building_type_group` (data type: string; units: n/a; in_basic_metadata_file: true): A building categorization that consolidates multiple ComStock building types into single categories
Allowable enumerations: `Education|Food Sales|Food Service|Healthcare|Lodging|Mercantile|Office|Warehouse and Storage`

`in.county_name` (data type: string; units: n/a; in_basic_metadata_file: true): State abbreviation and county name
Allowable enumerations: `TX, Winkler County|VA, Pulaski County|OR, Wallowa County|MI, Benzie County|NC, Stokes County|MI, Eaton County|MD, Calvert County|CA, Ventura County|NC, Franklin County|TX, Palo Pinto County|...too many to list`

`in.economizer_changeover_temperature_fault_applicable` (data type: boolean; units: n/a; in_basic_metadata_file: false): Indicates whether the economizer changeover temperature fault is applicable

`in.economizer_damper_stuck_fault_applicable` (data type: boolean; units: n/a; in_basic_metadata_file: false): Indicates whether the economizer damper stuck fault is applicable

`in.economizer_damper_stuck_fault_timing` (data type: string; units: n/a; in_basic_metadata_file: false): Month when the economizer damper stuck fault happens if applicable
Allowable enumerations: `Fault apr|Fault aug|Fault dec|Fault feb|Fault jan|Fault jul|Fault jun|Fault mar|Fault may|Fault nov|Fault oct|Fault sep|NA|No fault`

`in.ejscreen_census_tract_percentile_for_demographic_index` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for Demographic Index in building's census tract. See EPA EJSCREEN documentation for details.

`in.ejscreen_census_tract_percentile_for_less_than_hs_educ` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for % less than high school in building's census tract. See EPA EJSCREEN documentation for details.

`in.ejscreen_census_tract_percentile_for_low_income` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for % low-income in building's census tract. See EPA EJSCREEN documentation for details.

`in.ejscreen_census_tract_percentile_for_people_in_ling_isol` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for % of individuals in linguistic isolation in building's census tract. See EPA EJSCREEN documentation for details.

`in.ejscreen_census_tract_percentile_for_people_of_color` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for % people of color in building's census tract. See EPA EJSCREEN documentation for details.

`in.ejscreen_census_tract_percentile_for_people_over_64` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for % over age 64 in building's census tract. See EPA EJSCREEN documentation for details.

`in.ejscreen_census_tract_percentile_percent_people_under_5` (data type: float; units: n/a; in_basic_metadata_file: false): Percentile for % under age 5 in building's census tract. See EPA EJSCREEN documentation for details.

`in.electric_utility_eia_code` (data type: integer; units: n/a; in_basic_metadata_file: false): The EIA ID of the electric utility for this building

`in.energy_code_followed_during_last_hvac_replacement` (data type: string; units: n/a; in_basic_metadata_file: true): Specifies the energy code used to determine HVAC system types, efficiencies, and controls
Allowable enumerations: `ComStock 90.1-2004|ComStock 90.1-2007|ComStock 90.1-2010|ComStock 90.1-2013|ComStock DEER 1985|ComStock DEER 1996|ComStock DEER 2003|ComStock DEER 2007|ComStock DEER 2011|ComStock DEER 2014|ComStock DEER 2015|ComStock DEER 2017|ComStock DEER Pre-1975|ComStock DOE Ref 1980-2004|ComStock DOE Ref Pre-1980`

`in.energy_code_followed_during_last_int_equipment_replacement` (data type: string; units: n/a; in_basic_metadata_file: true): Specifies the energy code used to determine interior equipment loads
Allowable enumerations: `ComStock 90.1-2004|ComStock 90.1-2007|ComStock 90.1-2010|ComStock 90.1-2013|ComStock DEER 1985|ComStock DEER 1996|ComStock DEER 2003|ComStock DEER 2007|ComStock DEER 2011|ComStock DEER 2014|ComStock DEER 2015|ComStock DEER 2017|ComStock DOE Ref 1980-2004`

`in.energy_code_followed_during_last_roof_replacement` (data type: string; units: n/a; in_basic_metadata_file: true): Specifies the energy code used to determine roof insulation values
Allowable enumerations: `ComStock 90.1-2004|ComStock 90.1-2007|ComStock 90.1-2010|ComStock 90.1-2013|ComStock DEER 1985|ComStock DEER 1996|ComStock DEER 2003|ComStock DEER 2007|ComStock DEER 2011|ComStock DEER 2014|ComStock DEER 2015|ComStock DEER 2017|ComStock DEER Pre-1975|ComStock DOE Ref 1980-2004|ComStock DOE Ref Pre-1980`

`in.energy_code_followed_during_last_svc_water_htg_replacement` (data type: string; units: n/a; in_basic_metadata_file: true): Specifies the energy code used to determine service water heating efficiencies
Allowable enumerations: `ComStock 90.1-2004|ComStock 90.1-2007|ComStock 90.1-2010|ComStock 90.1-2013|ComStock DEER 1985|ComStock DEER 1996|ComStock DEER 2003|ComStock DEER 2007|ComStock DEER 2011|ComStock DEER 2014|ComStock DEER 2015|ComStock DEER 2017|ComStock DOE Ref 1980-2004`

`in.energy_code_followed_during_last_walls_replacement` (data type: string; units: n/a; in_basic_metadata_file: true): Specifies the energy code used to determine wall insulation values
Allowable enumerations: `ComStock 90.1-2004|ComStock 90.1-2007|ComStock 90.1-2010|ComStock 90.1-2013|ComStock DEER 1985|ComStock DEER 1996|ComStock DEER 2003|ComStock DEER 2007|ComStock DEER 2011|ComStock DEER 2014|ComStock DEER 2015|ComStock DEER 2017|ComStock DEER Pre-1975|ComStock DOE Ref 1980-2004|ComStock DOE Ref Pre-1980`

`in.energy_code_followed_during_original_building_construction` (data type: string; units: n/a; in_basic_metadata_file: true): Energy code assumed to have been followed when the building was constructed, which sets the baseline envelope, HVAC, lighting and service water heating assumptions
Allowable enumerations: `ComStock 90.1-2004|ComStock 90.1-2007|ComStock 90.1-2010|ComStock 90.1-2013|ComStock DEER 1985|ComStock DEER 1996|ComStock DEER 2003|ComStock DEER 2007|ComStock DEER 2011|ComStock DEER 2014|ComStock DEER 2015|ComStock DEER 2017|ComStock DEER Pre-1975|ComStock DOE Ref 1980-2004|ComStock DOE Ref Pre-1980`

`in.heating_fuel` (data type: string; units: n/a; in_basic_metadata_file: true): Building primary HVAC heating fuel source
Allowable enumerations: `DistrictHeating|Electricity|FuelOil|NaturalGas|Propane`

`in.hvac_category` (data type: string; units: n/a; in_basic_metadata_file: true): A basic categorization of HVAC system typologies
Allowable enumerations: `Multizone CAV/VAV|Residential Style Central Systems|Small Packaged Unit|Zone-by-Zone`

`in.hvac_combined_type` (data type: string; units: n/a; in_basic_metadata_file: true): A combination of the HVAC ventilation, heating, and cooling categorizations
Allowable enumerations: `Central Multi-zone VAV RTU_Boiler _ACC|Central Multi-zone VAV RTU_Boiler _DX|Central Multi-zone VAV RTU_Boiler _WCC|Central Multi-zone VAV RTU_District_ACC|Central Multi-zone VAV RTU_District_DX|Central Multi-zone VAV RTU_District_District|Central Multi-zone VAV RTU_District_WCC|Central Multi-zone VAV RTU_Electric Resistance_ACC|Central Multi-zone VAV RTU_Electric Resistance_DX|Central Multi-zone VAV RTU_Electric Resistance_WCC|Central Multi-zone VAV RTU_Furnace_DX|Central Single-zone RTU_ASHP_ASHP|Central Single-zone RTU_Boiler _DX|Central Single-zone RTU_District_DX|Central Single-zone RTU_Electric Resistance_DX|Central Single-zone RTU_Furnace_DX|DOAS+Zone terminal equipment_Boiler _ACC|DOAS+Zone terminal equipment_Boiler _WCC|DOAS+Zone terminal equipment_District_District|DOAS+Zone terminal equipment_District_WCC|DOAS+Zone terminal equipment_Electric Resistance_District|DOAS+Zone terminal equipment_Electric Resistance_WCC|DOAS+Zone terminal equipment_GSHP_GSHP|DOAS+Zone terminal equipment_WSHP_WSHP|Residential forced air_Furnace_DX|Zone terminal equipment_ASHP_ASHP|Zone terminal equipment_Boiler _DX|Zone terminal equipment_Electric Resistance_DX|Zone terminal equipment_Furnace_DX`

`in.hvac_cool_type` (data type: string; units: n/a; in_basic_metadata_file: false): A basic categorization of the HVAC cooling type
Allowable enumerations: `ACC|ASHP|DX|District|GSHP|WCC|WSHP`

`in.hvac_heat_type` (data type: string; units: n/a; in_basic_metadata_file: false): A basic categorization of the HVAC heating type
Allowable enumerations: `ASHP|Boiler |District|Electric Resistance|Furnace|GSHP|WSHP`

`in.hvac_night_variability` (data type: string; units: n/a; in_basic_metadata_file: false): Specifies the HVAC nighttime hvac operation used in model, which impacts fan and ventilation behavior during unoccupied times
Allowable enumerations: `default_nochange|night_fancycle_novent|night_fancycle_vent|night_fanon_vent`

`in.hvac_system_type` (data type: string; units: n/a; in_basic_metadata_file: true): Building primary HVAC system type
Allowable enumerations: `DOAS with fan coil air-cooled chiller with boiler|DOAS with fan coil chiller with baseboard electric|DOAS with fan coil chiller with boiler|DOAS with fan coil chiller with district hot water|DOAS with fan coil district chilled water with baseboard electric|DOAS with fan coil district chilled water with district hot water|DOAS with water source heat pumps cooling tower with boiler|DOAS with water source heat pumps with ground source heat pump|PSZ-AC with district hot water|PSZ-AC with electric coil|PSZ-AC with gas boiler|PSZ-AC with gas coil|PSZ-HP|PTAC with electric coil|PTAC with gas boiler|PTAC with gas coil|PTHP|PVAV with PFP boxes|PVAV with district hot water reheat|PVAV with gas boiler reheat|PVAV with gas heat with electric reheat|Residential AC with residential forced air furnace|VAV air-cooled chiller with PFP boxes|VAV air-cooled chiller with district hot water reheat|VAV air-cooled chiller with gas boiler reheat|VAV chiller with PFP boxes|VAV chiller with district hot water reheat|VAV chiller with gas boiler reheat|VAV district chilled water with district hot water reheat`

`in.hvac_vent_type` (data type: string; units: n/a; in_basic_metadata_file: false): A basic categorization of the HVAC ventilation type
Allowable enumerations: `Central Multi-zone VAV RTU|Central Single-zone RTU|DOAS+Zone terminal equipment|Residential forced air|Zone terminal equipment`

`in.interior_lighting_generation` (data type: string; units: n/a; in_basic_metadata_file: true): The technology used for interior lighting in the building
Allowable enumerations: `gen1_t12_incandescent|gen2_t8_halogen|gen3_t5_cfl|gen4_led|gen5_led`

`in.iso_rto_region` (data type: string; units: n/a; in_basic_metadata_file: false): Electric system ISO/RTO region
Allowable enumerations: `NotApplicable|CAISO|NYISO|MISO|PJM|SPP|NEISO|ERCOT`

`in.nhgis_county_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): County identifier where the model is located, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G4200550|G3700510|G1600610|G4803390|G4601210|G1300970|G3100010|G2700130|G3101690|G1901310|...too many to list`

`in.nhgis_puma_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): Census PUMA identifier where the model is located, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G35000802|G47000400|G13002200|G42003502|G42001702|G37001802|G48006500|G04000700|G34000905|G42000801|...too many to list`

`in.nhgis_state_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): State identifier where the model is located, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G010|G020|G040|G050|G060|G080|G090|G100|G110|G120|...too many to list`

`in.nhgis_tract_gisjoin` (data type: string; units: n/a; in_basic_metadata_file: true): Census tract identifier where the model is located, according to format of https://www.nhgis.org/geographic-crosswalks#details
Allowable enumerations: `G1201030024805|G1201170021311|G2400310701503|G1600570005400|G1500070040301|G4701310965800|G5100590491303|G0600970153804|G4803750011700|G4100670031613|...too many to list`

`in.number_of_stories` (data type: string; units: n/a; in_basic_metadata_file: false): Building number of stories above grade

`in.number_stories` (data type: string; units: n/a; in_basic_metadata_file: true): Specifies the number of stories of the building
Allowable enumerations: `1|2|3|4|5|6|7|8|9|10|11|12|13|14|15_25|over_25`

`in.ownership_type` (data type: string; units: n/a; in_basic_metadata_file: false): Type of organization or legal entity that owns the building
Allowable enumerations: `federal|leased|local|owner_occupied|state`

`in.party_responsible_for_operation` (data type: string; units: n/a; in_basic_metadata_file: false): Who is responsible for the operation of the energy systems in the building
Allowable enumerations: `building_owner|building_owner_or_tenant|other|prop_manager`

`in.purchase_input_responsibility` (data type: string; units: n/a; in_basic_metadata_file: false): Who has the most direct input on decisions regarding purchases of energy-related equipment
Allowable enumerations: `building_owner|building_owner_or_tenant|other|prop_manager`

`in.reeds_balancing_area` (data type: string; units: n/a; in_basic_metadata_file: false): Balancing area ID for the NREL ReEDS modeling tool
Allowable enumerations: `1|2|3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20|21|22|23|24|25|26|27|28|29|30|31|32|33|34|35|36|37|38|39|40|41|42|43|44|45|46|47|48|49|50|51|52|53|54|55|56|57|58|59|60|61|62|63|64|65|66|67|68|69|70|71|72|73|74|75|76|77|78|79|80|81|82|83|84|85|86|87|88|89|90|91|92|93|94|95|96|97|98|99|100|101|102|103|104|105|106|107|108|109|110|111|112|113|114|115|116|117|118|119|120|121|122|123|124|125|126|127|128|129|130|131|132|133|134|NotApplicable`

`in.refrigeration_technology_level` (data type: string; units: n/a; in_basic_metadata_file: false): Refrigeration technology level assigned to the baseline model (old, new or advanced); NA for the building types it does not apply to (offices, outpatient, retail, small hotels, strip malls, warehouses)
Allowable enumerations: `NA|advanced|new|old`

`in.rotation..degrees` (data type: string; units: degrees; in_basic_metadata_file: false): Building Rotation off of North axis (positive value is clockwise)

`in.sampling_region_id` (data type: integer; units: n/a; in_basic_metadata_file: false): Region assigned through the sampling process

`in.service_water_heating_fuel` (data type: string; units: n/a; in_basic_metadata_file: true): Building primary service water heating fuel source
Allowable enumerations: `DistrictHeating|Electricity|FuelOil|NaturalGas|Propane`

`in.size_bin_id` (data type: integer; units: n/a; in_basic_metadata_file: false): Size bin assigned through the sampling process - this is a function of building type

`in.sqft..ft2` (data type: float; units: ft2; in_basic_metadata_file: true): Building total floor area

`in.state` (data type: string; units: n/a; in_basic_metadata_file: true): Postal abbreviation of state
Allowable enumerations: `AK|AL|AR|AZ|CA|CO|CT|DC|DE|FL|...too many to list`

`in.state_name` (data type: string; units: n/a; in_basic_metadata_file: true): Full name of state
Allowable enumerations: `Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|District of Columbia|Florida|...too many to list`

`in.tstat_at_least_one_clg_setback` (data type: boolean; units: n/a; in_basic_metadata_file: false): Cooling setbacks present in at least one zone, or not

`in.tstat_at_least_one_htg_setback` (data type: boolean; units: n/a; in_basic_metadata_file: false): Heating setbacks present in at least one zone, or not

`in.tstat_clg_delta_f..delta_f` (data type: string; units: delta_f; in_basic_metadata_file: false): Cooling thermostat unoccupied setpoint temperature delta from primary occupied cooling setpoint. A value of '999' indicates default values were used for model

`in.tstat_clg_sp_f..f` (data type: string; units: f; in_basic_metadata_file: false): Cooling thermostat occupied setpoint. A value of '999' indicates default values were used for model

`in.tstat_has_clg_setback_all` (data type: boolean; units: n/a; in_basic_metadata_file: false): Cooling setbacks present in all thermostats, or not

`in.tstat_has_htg_setback_all` (data type: boolean; units: n/a; in_basic_metadata_file: false): Heating setbacks present in all thermostats, or not

`in.tstat_htg_delta_f..delta_f` (data type: string; units: delta_f; in_basic_metadata_file: false): Heating thermostat unoccupied setpoint temperature delta from primary occupied heating setpoint. A value of '999' indicates default values were used for model

`in.tstat_htg_sp_f..f` (data type: string; units: f; in_basic_metadata_file: false): Heating thermostat occupied setpoint. A value of '999' indicates default values were used for model

`in.upgrade_measure_id` (data type: string; units: n/a; in_basic_metadata_file: true): Measure or package identifier from measure_name_crosswalk.csv (for example hvac_0018 or pkg_0003; baseline for the baseline). It stays the same across releases, while upgrade numbers and names can change
Allowable enumerations: `baseline|dr_0001|dr_0002|dr_0003|dr_0004|dr_0005|dr_0006|dr_0007|dr_0008|dr_0009|dr_0010|dr_0011|env_0001|env_0002|env_0003|env_0004|env_0005|env_0006|gen_0001|gen_0002|hvac_0001|hvac_0002|hvac_0003|hvac_0004|hvac_0005|hvac_0006|hvac_0007|hvac_0008|hvac_0009|hvac_0010|hvac_0011|hvac_0012|hvac_0013|hvac_0014|hvac_0015|hvac_0016|hvac_0017|hvac_0018|hvac_0019|hvac_0020|hvac_0021|hvac_0022|hvac_0023|hvac_0024|hvac_0025|hvac_0026|hvac_0027|hvac_0028|hvac_0029|hvac_0030|hvac_0031|hvac_0032|hvac_0033|hvac_0034|ltg_0001|ltg_0002|pkg_0001|pkg_0002|pkg_0003|pkg_0004|pkg_0005|pkg_0006|pkg_0007|pkg_0008|pkg_0009|pkg_0010|pkg_0011|pkg_0012|ppl_0001|ref_0001`

`in.upgrade_name` (data type: string; units: n/a; in_basic_metadata_file: true): Name of upgrade if an upgrade was run. A heat pump RTU name states its lockout, the outdoor temperature below which the heat pump stops heating, only when it is not 0F; one without a lockout in its name locks out at 0F.
Allowable enumerations: `Advanced RTU|Advanced RTU Controls|Air Side Economizers for AHUs|Baseline|Chiller Replacement|Code Envelope|Commercial HVAC Challenge HP RTU, Electric Backup, -10F Lockout|Commercial HVAC Challenge HP RTU, Original Heating Fuel Backup, -10F Lockout|Commercial HVAC Challenge HP RTU, Typical Performance, Original Heating Fuel Backup, -10F Lockout|Condensing Gas Boilers|Console Water-to-Air Geothermal Heat Pump|DOAS HP Minisplits|Demand Control Ventilation|Demand Flexibility, Lighting Control (GEB Gem), Load Shed for Grid Peak Reduction|Demand Flexibility, Lighting Control, Load Shed for Daily Bldg Peak Reduction|Demand Flexibility, Lighting Control, Load Shed for Daily GHG Emission Reduction|Demand Flexibility, Lighting Control, Load Shed for Grid Peak Reduction|Demand Flexibility, Plug Load Control (GEB Gem), Load Shed for Grid Peak Reduction|Demand Flexibility, Precool (GEB Gem), Load Shift for Grid Peak Reduction|Demand Flexibility, Preheat (GEB Gem), Load Shift for Grid Peak Reduction|Demand Flexibility, Thermostat Control (GEB Gem), Load Shed for Grid Peak Reduction|Demand Flexibility, Thermostat Control, Load Shed for Daily Bldg Peak Reduction|Demand Flexibility, Thermostat Control, Load Shed for Grid Peak Reduction|Demand Flexibility, Thermostat Control, Load Shift for Daily Bldg Peak Reduction|Electric Kitchen Equipment|Electric Resistance Boilers|Energy Recovery for AHUs|Fan Static Pressure Reset for Multizone VAV|HP Boiler, Electric Backup|HP Boiler, Gas Backup|Hydronic Water-to-Water Geothermal Heat Pump|Ideal Thermal Air Loads|LED Lighting|Lighting Controls|New Windows|Package 1, Wall + Roof Insulation + New Windows|Package 10, Package 1 + Package 6|Package 11, Package 10 + LED Lighting|Package 12, Photovoltaics with 40pct Roof Coverage + Roof Insulation|Package 2, LED Lighting + Variable Speed HP RTU or HP Boilers|Package 3, Package 1 + Package 2|Package 4, Package 2 with Standard Performance HP RTU|Package 5, Variable Speed HP RTU or HP Boilers + Economizer + DCV + Energy Recovery|Package 6, Hydronic GHP or Packaged GHP or Console GHP|Package 7, Demand Flexibility, Lighting + Thermostat Control, Load Shed for Grid Peak Reduction|Package 8, Demand Flexibility, Lighting + Thermostat Control Load Shed for Daily Bldg Peak Reduction + PV|Package 9, Demand Flexibility, Lighting + Thermostat Control, Load Shed for Daily Bldg Peak Reduction|Packaged Water-to-Air Geothermal Heat Pump|Photovoltaics with 40pct Roof Coverage|Photovoltaics with 40pct Roof Coverage + Battery Storage|Roof Insulation|Secondary Windows|Standard Performance HP RTU using Lab Data, Electric Backup|Standard Performance HP RTU, Electric Backup|Standard Performance HP RTU, Electric Backup + New Windows|Standard Performance HP RTU, Electric Backup + Roof Insulation|Standard Performance HP RTU, Electric Backup, 2F Unoccupied Htg Thermostat Setback|Standard Performance HP RTU, Electric Backup, 32F Lockout|Standard Performance HP RTU, Original Heating Fuel Backup, 30F Fuel and 0F Electric Lockout|Thermostat Setbacks|Unoccupied AHU Control|Upgrade Refrigeration|VFD Pumps|VRF with 25pct Upsizing Allowance|VRF with DOAS|Variable Speed HP RTU, Electric Backup|Variable Speed HP RTU, Electric Backup, Energy Recovery|Variable Speed HP RTU, Original Heating Fuel Backup|Wall Insulation|Window Film`

`in.vintage` (data type: string; units: n/a; in_basic_metadata_file: true): A roughly decadal binning of building construction corresponding to CBECS 2018 vintage bins
Allowable enumerations: `1946 to 1959|1960 to 1969|1970 to 1979|1980 to 1989|1990 to 1999|2000 to 2012|2013 to 2018|Before 1946`

`in.wall_construction_type` (data type: string; units: n/a; in_basic_metadata_file: false): The type of construction used for exterior walls
Allowable enumerations: `Mass|Metal Building|SteelFramed|WoodFramed`

`in.weekday_opening_time..hr` (data type: string; units: hr; in_basic_metadata_file: false): Building weekday start hour which impacts the start time of schedules

`in.weekday_operating_hours..hr` (data type: string; units: hr; in_basic_metadata_file: false): Building duration of weekday hours of operation which influences duration of schedules

`in.weekend_opening_time..hr` (data type: string; units: hr; in_basic_metadata_file: false): Building weekend start hour which impacts the start time of schedules

`in.weekend_operating_hours..hr` (data type: string; units: hr; in_basic_metadata_file: false): Building duration of weekend hours of operation which influences duration of schedules

`in.window_to_wall_ratio_category` (data type: string; units: n/a; in_basic_metadata_file: false): The bin describing the building's window-to-wall ratio
Allowable enumerations: `11_25pct|26_50pct|2_10pct|51_75pct|76_100pct|_1pct`

`in.window_type` (data type: string; units: n/a; in_basic_metadata_file: true): Type of windows in the model
Allowable enumerations: `Double - LowE - Clear - Aluminum|Double - LowE - Clear - Thermally Broken Aluminum|Double - LowE - Tinted/Reflective - Aluminum|Double - LowE - Tinted/Reflective - Thermally Broken Aluminum|Double - No LowE - Clear - Aluminum|Double - No LowE - Tinted/Reflective - Aluminum|Single - No LowE - Clear - Aluminum|Single - No LowE - Clear - Wood|Single - No LowE - Tinted/Reflective - Aluminum|Single - No LowE - Tinted/Reflective - Wood|Triple - LowE - Clear - Thermally Broken Aluminum|Triple - LowE - Tinted/Reflective - Thermally Broken Aluminum`

`in.year_built` (data type: string; units: n/a; in_basic_metadata_file: true): Year of original building construction

## out.co_emissions.*

3 columns whose name starts with `out.co_emissions.`.

`out.co_emissions.fuel_oil..co_kg` (data type: float; units: co_kg; in_basic_metadata_file: false): annual carbon monoxide emissions from total on-site fuel oil use

`out.co_emissions.natural_gas..co_kg` (data type: float; units: co_kg; in_basic_metadata_file: false): annual carbon monoxide emissions from total on-site natural gas use

`out.co_emissions.propane..co_kg` (data type: float; units: co_kg; in_basic_metadata_file: false): annual carbon monoxide emissions from total on-site propane use

## out.district_cooling.*

8 columns whose name starts with `out.district_cooling.`.

`out.district_cooling.cooling.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual district cooling energy consumption for cooling end use

`out.district_cooling.cooling.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual district cooling energy consumption for cooling per unit floor area

`out.district_cooling.cooling.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in district cooling energy for the cooling end use

`out.district_cooling.cooling.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in district cooling energy for the cooling end use on a per area basis

`out.district_cooling.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site district cooling consumption

`out.district_cooling.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual district cooling energy consumption for all end uses per unit floor area

`out.district_cooling.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in district cooling energy for the total end use

`out.district_cooling.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in district cooling energy for the total end use on a per area basis

## out.district_heating.*

12 columns whose name starts with `out.district_heating.`.

`out.district_heating.heating.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual district heating energy consumption for heating end use

`out.district_heating.heating.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual district heating energy consumption for heating per unit floor area

`out.district_heating.heating.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in district heating energy for the heating end use

`out.district_heating.heating.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in district heating energy for the heating end use on a per area basis

`out.district_heating.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site district heating consumption

`out.district_heating.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual district heating energy consumption for all end uses per unit floor area

`out.district_heating.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in district heating energy for the total end use

`out.district_heating.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in district heating energy for the total end use on a per area basis

`out.district_heating.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual district service water heating energy consumption for water systems end use

`out.district_heating.water_systems.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual district heating energy consumption for water systems per unit floor area

`out.district_heating.water_systems.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in district heating energy for the water systems end use

`out.district_heating.water_systems.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in district heating energy for the water systems end use on a per area basis

## out.electricity.*

73 columns whose name starts with `out.electricity.`.

`out.electricity.cooling.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual cooling electricity energy consumption

`out.electricity.cooling.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for cooling per unit floor area

`out.electricity.cooling.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the cooling end use

`out.electricity.cooling.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the cooling end use on a per area basis

`out.electricity.exterior_lighting.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual exterior lighting electricity energy consumption

`out.electricity.exterior_lighting.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for exterior lighting per unit floor area

`out.electricity.exterior_lighting.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the exterior lighting end use

`out.electricity.exterior_lighting.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the exterior lighting end use on a per area basis

`out.electricity.fans.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual fan electricity energy consumption

`out.electricity.fans.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for fans per unit floor area

`out.electricity.fans.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the fans end use

`out.electricity.fans.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the fans end use on a per area basis

`out.electricity.heat_recovery.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual heat recovery electricity energy consumption

`out.electricity.heat_recovery.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for heat recovery per unit floor area

`out.electricity.heat_recovery.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the heat recovery end use

`out.electricity.heat_recovery.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the heat recovery end use on a per area basis

`out.electricity.heat_rejection.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual heat rejection electricity energy consumption

`out.electricity.heat_rejection.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for heat rejection per unit floor area

`out.electricity.heat_rejection.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the heat rejection end use

`out.electricity.heat_rejection.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the heat rejection end use on a per area basis

`out.electricity.heating.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual heating electricity energy consumption

`out.electricity.heating.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for heating per unit floor area

`out.electricity.heating.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the heating end use

`out.electricity.heating.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the heating end use on a per area basis

`out.electricity.interior_equipment.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual interior equipment electricity energy consumption

`out.electricity.interior_equipment.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for interior equipment per unit floor area

`out.electricity.interior_equipment.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the interior equipment end use

`out.electricity.interior_equipment.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the interior equipment end use on a per area basis

`out.electricity.interior_lighting.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual interior lighting electricity energy consumption

`out.electricity.interior_lighting.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for interior lighting per unit floor area

`out.electricity.interior_lighting.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the interior lighting end use

`out.electricity.interior_lighting.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the interior lighting end use on a per area basis

`out.electricity.net.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Annual net electricity energy consumption in kWh with negative values indicating excess onsite electricity generation sent back to the grid.

`out.electricity.net.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for all end uses net of on-site generation per unit floor area

`out.electricity.net.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual savings in net electricity energy on a per area basis including onsite generation and electricity sent back to grid. Negative net consumption means generation.

`out.electricity.net.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual savings in net electricity energy on a per area basis including onsite generation and electricity sent back to grid. Negative net consumption means generation.

`out.electricity.pumps.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual pump electricity energy consumption

`out.electricity.pumps.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for pumps per unit floor area

`out.electricity.pumps.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the pumps end use

`out.electricity.pumps.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the pumps end use on a per area basis

`out.electricity.purchased.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: true): Annual purchased electricity which does not include negative net metering from onsite generation.

`out.electricity.purchased.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for purchased (grid) electricity per unit floor area

`out.electricity.purchased.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in purchased electricity energy.

`out.electricity.purchased.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in purchased electricity energy.

`out.electricity.pv.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Annual PV electricity energy consumption in kWh, negative values indicate generation

`out.electricity.pv.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for photovoltaic generation per unit floor area

`out.electricity.pv.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the PV end use. Negative values indicate generation.

`out.electricity.pv.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the PV end use on a per area basis. Negative values indicate generation.

`out.electricity.refrigeration.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual commercial refrigeration electricity energy consumption

`out.electricity.refrigeration.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for refrigeration per unit floor area

`out.electricity.refrigeration.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the refrigeration end use

`out.electricity.refrigeration.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the refrigeration end use on a per area basis

`out.electricity.total.apr.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during April

`out.electricity.total.aug.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during August

`out.electricity.total.dec.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during December

`out.electricity.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site electricity energy consumption

`out.electricity.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for all end uses per unit floor area

`out.electricity.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the total end use

`out.electricity.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the total end use on a per area basis

`out.electricity.total.feb.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during February

`out.electricity.total.jan.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during January

`out.electricity.total.jul.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during July

`out.electricity.total.jun.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during June

`out.electricity.total.mar.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during March

`out.electricity.total.may.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during May

`out.electricity.total.nov.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during November

`out.electricity.total.oct.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during October

`out.electricity.total.peak_demand..kw` (data type: float; units: kw; in_basic_metadata_file: false): Building annual peak electric demand

`out.electricity.total.sep.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Total electricity energy consumption during September

`out.electricity.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual service water heating electricity energy consumption

`out.electricity.water_systems.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual electricity energy consumption for water systems per unit floor area

`out.electricity.water_systems.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in electricity energy for the water systems end use

`out.electricity.water_systems.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in electricity energy for the water systems end use on a per area basis

## out.emissions.*

296 columns whose name starts with `out.emissions.`.

`out.emissions.district_cooling..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total district cooling use

`out.emissions.district_cooling.cooling..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from district cooling for cooling use

`out.emissions.district_cooling.enduse_group.hvac..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac district cooling use

`out.emissions.district_heating..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total district heating use

`out.emissions.district_heating.enduse_group.hvac..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac district heating use

`out.emissions.district_heating.heating..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from district heating for heating use

`out.emissions.district_heating.water_systems..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site water systems district heating use

`out.emissions.electricity.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Average Emissions Rate 95% decarb by 2035 non-levelized emissions intensity values from 2023

`out.emissions.electricity.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Average Emissions Rate 95% decarb by 2050 non-levelized emissions intensity values from 2023

`out.emissions.electricity.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Average Emissions Rate high renewable energy cost non-levelized emissions intensity values from 2023

`out.emissions.electricity.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Average Emissions Rate low renewable energy cost non-levelized emissions intensity values from 2023

`out.emissions.electricity.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Average Emissions Rate mid case non-levelized emissions intensity values from 2023

`out.emissions.electricity.cooling.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.cooling.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.cooling.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.cooling.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.cooling.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.cooling.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.cooling.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.cooling.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.cooling.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.cooling.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.cooling.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.cooling.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.cooling.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.cooling.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.cooling.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.cooling.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.cooling.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.cooling.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.cooling.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.cooling.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.cooling.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.cooling.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.cooling.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.cooling.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.cooling.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.cooling.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.cooling.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.cooling.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.cooling.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the cooling end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2018 state emissions intensity values

`out.emissions.electricity.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2018 subregion emissions intensity values

`out.emissions.electricity.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2019 state emissions intensity values

`out.emissions.electricity.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2019 subregion emissions intensity values

`out.emissions.electricity.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2020 state emissions intensity values

`out.emissions.electricity.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2020 subregion emissions intensity values

`out.emissions.electricity.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2021 state emissions intensity values

`out.emissions.electricity.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using eGRID 2021 subregion emissions intensity values

`out.emissions.electricity.enduse_group.hvac.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Average Emissions Rate 95% decarb by 2035 non-levelized emissions intensity values from 2023

`out.emissions.electricity.enduse_group.hvac.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Average Emissions Rate 95% decarb by 2050 non-levelized emissions intensity values from 2023

`out.emissions.electricity.enduse_group.hvac.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Average Emissions Rate high renewable energy cost non-levelized emissions intensity values from 2023

`out.emissions.electricity.enduse_group.hvac.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Average Emissions Rate low renewable energy cost non-levelized emissions intensity values from 2023

`out.emissions.electricity.enduse_group.hvac.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Average Emissions Rate mid case non-levelized emissions intensity values from 2023

`out.emissions.electricity.enduse_group.hvac.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2018 state emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2018 subregion emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2019 state emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2019 subregion emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2020 state emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2020 subregion emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2021 state emissions intensity values

`out.emissions.electricity.enduse_group.hvac.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with eGRID 2021 subregion emissions intensity values

`out.emissions.electricity.enduse_group.hvac.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 15 years starting in 2025

`out.emissions.electricity.enduse_group.hvac.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 25 years starting in 2025

`out.emissions.electricity.enduse_group.hvac.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2050 emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2050 emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2025

`out.emissions.electricity.enduse_group.hvac.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 25 years starting in 2025

`out.emissions.electricity.enduse_group.hvac.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.enduse_group.hvac.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2025

`out.emissions.electricity.enduse_group.hvac.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 25 years starting in 2025

`out.emissions.electricity.enduse_group.hvac.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac electricity use with Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.exterior_lights.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.exterior_lights.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.exterior_lights.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.exterior_lights.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.exterior_lights.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.exterior_lights.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.exterior_lights.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.exterior_lights.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.exterior_lights.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.exterior_lights.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.exterior_lights.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.exterior_lights.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.exterior_lights.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.exterior_lights.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.exterior_lights.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the exterior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.heating.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.heating.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.heating.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.heating.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.heating.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.heating.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.heating.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.heating.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.heating.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.heating.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.heating.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.heating.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.heating.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.heating.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.heating.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.heating.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.heating.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.heating.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.heating.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.heating.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.heating.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.heating.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.heating.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.heating.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.heating.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.heating.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.heating.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.heating.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.heating.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the heating end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_equipment.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.interior_equipment.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.interior_equipment.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.interior_equipment.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.interior_equipment.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.interior_equipment.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.interior_equipment.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.interior_equipment.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.interior_equipment.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.interior_equipment.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.interior_equipment.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.interior_equipment.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_equipment.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.interior_equipment.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.interior_equipment.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior equipment end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_lights.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.interior_lights.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.interior_lights.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.interior_lights.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.interior_lights.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.interior_lights.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.interior_lights.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.interior_lights.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.interior_lights.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.interior_lights.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.interior_lights.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.interior_lights.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.interior_lights.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.interior_lights.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.interior_lights.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.interior_lights.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.interior_lights.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.interior_lights.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.interior_lights.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.interior_lights.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.interior_lights.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the interior_lights end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 15 years starting in 2025

`out.emissions.electricity.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 25 years starting in 2025

`out.emissions.electricity.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2035 emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2050 emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate 95% decarb by 2050 emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2025

`out.emissions.electricity.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 25 years starting in 2025

`out.emissions.electricity.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2025

`out.emissions.electricity.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 25 years starting in 2025

`out.emissions.electricity.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site electricity use using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 30 years starting in 2023

`out.emissions.electricity.refrigeration.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.refrigeration.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.refrigeration.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.refrigeration.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.refrigeration.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.refrigeration.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.refrigeration.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.refrigeration.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.refrigeration.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.refrigeration.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.refrigeration.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.refrigeration.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.refrigeration.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.refrigeration.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.refrigeration.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.refrigeration.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.refrigeration.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.refrigeration.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.refrigeration.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.refrigeration.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.refrigeration.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the refrigeration end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.shoulder_daily_average.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during shoulder season from electricity use, using eGRID 2021 state emissions intensity values

`out.emissions.electricity.shoulder_daily_average.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during shoulder season from electricity use, using eGRID 2021 subregion emissions intensity values

`out.emissions.electricity.shoulder_daily_average.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during shoulder season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.shoulder_daily_average.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during shoulder season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.shoulder_daily_average.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during shoulder season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.summer_daily_average.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during summer season from electricity use, using eGRID 2021 state emissions intensity values

`out.emissions.electricity.summer_daily_average.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during summer season from electricity use, using eGRID 2021 subregion emissions intensity values

`out.emissions.electricity.summer_daily_average.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during summer season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.summer_daily_average.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during summer season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.summer_daily_average.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during summer season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.water_systems.aer_95_decarb_by_2035_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2035 scenario, non-levelized, from 2023

`out.emissions.electricity.water_systems.aer_95_decarb_by_2050_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 average emissions rate, 95% decarbonization by 2050 scenario, non-levelized, from 2023

`out.emissions.electricity.water_systems.aer_high_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 average emissions rate, high renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.water_systems.aer_low_re_cost_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 average emissions rate, low renewable energy cost scenario, non-levelized, from 2023

`out.emissions.electricity.water_systems.aer_mid_case_from_2023..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 average emissions rate, mid case scenario, non-levelized, from 2023

`out.emissions.electricity.water_systems.egrid_2018_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2018 state emissions intensity

`out.emissions.electricity.water_systems.egrid_2018_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2018 subregion emissions intensity

`out.emissions.electricity.water_systems.egrid_2019_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2019 state emissions intensity

`out.emissions.electricity.water_systems.egrid_2019_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2019 subregion emissions intensity

`out.emissions.electricity.water_systems.egrid_2020_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2020 state emissions intensity

`out.emissions.electricity.water_systems.egrid_2020_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2020 subregion emissions intensity

`out.emissions.electricity.water_systems.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2021 state emissions intensity

`out.emissions.electricity.water_systems.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using eGRID 2021 subregion emissions intensity

`out.emissions.electricity.water_systems.lrmer_95_decarb_by_2035_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_95_decarb_by_2035_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.water_systems.lrmer_95_decarb_by_2035_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.water_systems.lrmer_95_decarb_by_2035_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2035 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_95_decarb_by_2050_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_95_decarb_by_2050_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, 95% decarbonization by 2050 scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_high_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, high renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_low_re_cost_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.water_systems.lrmer_low_re_cost_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.water_systems.lrmer_low_re_cost_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, low renewable energy cost scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2023

`out.emissions.electricity.water_systems.lrmer_mid_case_15_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 15 years starting in 2025

`out.emissions.electricity.water_systems.lrmer_mid_case_25_2025_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 25 years starting in 2025

`out.emissions.electricity.water_systems.lrmer_mid_case_30_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Annual greenhouse gas emissions from electricity for the water systems end use, using Cambium 2022 long-run marginal emissions rate, mid case scenario, levelized over 30 years starting in 2023

`out.emissions.electricity.winter_daily_average.egrid_2021_state..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during winter season from electricity use, using eGRID 2021 state emissions intensity values

`out.emissions.electricity.winter_daily_average.egrid_2021_subregion..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during winter season from electricity use, using eGRID 2021 subregion emissions intensity values

`out.emissions.electricity.winter_daily_average.lrmer_high_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during winter season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate high renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.winter_daily_average.lrmer_low_re_cost_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during winter season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate low renewable energy cost emissions intensity values levelized over 15 years starting in 2023

`out.emissions.electricity.winter_daily_average.lrmer_mid_case_15_2023_start..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): Daily average greenhouse gas emissions during winter season from electricity use, using Cambium 2022 Long-Range Marginal Emissions Rate mid case emissions intensity values levelized over 15 years starting in 2023

`out.emissions.fuel_oil..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site fuel oil use

`out.emissions.fuel_oil.enduse_group.hvac..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac fuel oil use

`out.emissions.fuel_oil.heating..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site heating fuel oil use

`out.emissions.fuel_oil.water_systems..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site water systems fuel oil use

`out.emissions.natural_gas..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site natural gas use

`out.emissions.natural_gas.enduse_group.hvac..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac natural gas use

`out.emissions.natural_gas.heating..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site heating natural gas use

`out.emissions.natural_gas.interior_equipment..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site interior equipment natural gas use

`out.emissions.natural_gas.water_systems..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site water systems natural gas use

`out.emissions.propane..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from total on-site propane use

`out.emissions.propane.enduse_group.hvac..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site total hvac propane use

`out.emissions.propane.heating..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site heating propane use

`out.emissions.propane.water_systems..co2e_kg` (data type: float; units: co2e_kg; in_basic_metadata_file: false): annual greenhouse gas emissions from on-site water systems propane use

## out.fuel_oil.*

13 columns whose name starts with `out.fuel_oil.`.

`out.fuel_oil.generators.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual generator energy consumption for fuel oil no2

`out.fuel_oil.heating.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual heating energy consumption for fuel oil no2

`out.fuel_oil.heating.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual fuel oil energy consumption for heating per unit floor area

`out.fuel_oil.heating.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in fuel_oil energy for the heating end use

`out.fuel_oil.heating.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in fuel_oil energy for the heating end use on a per area basis

`out.fuel_oil.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site energy consumption for fuel oil no 2

`out.fuel_oil.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual fuel oil energy consumption for all end uses per unit floor area

`out.fuel_oil.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in fuel oil energy for the total end use

`out.fuel_oil.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in fuel oil energy for the total end use on a per area basis

`out.fuel_oil.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual service water heating energy consumption for fuel oil no2

`out.fuel_oil.water_systems.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual fuel oil energy consumption for water systems per unit floor area

`out.fuel_oil.water_systems.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in fuel oil energy for the water systems end use

`out.fuel_oil.water_systems.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in fuel oil energy for the water systems end use on a per area basis

## out.natural_gas.*

16 columns whose name starts with `out.natural_gas.`.

`out.natural_gas.heating.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual heating natural gas energy consumption

`out.natural_gas.heating.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual natural gas energy consumption for heating per unit floor area

`out.natural_gas.heating.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in natural gas energy for the heating end use

`out.natural_gas.heating.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in natural gas energy for the heating end use on a per area basis

`out.natural_gas.interior_equipment.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual interior equipment natural gas energy consumption

`out.natural_gas.interior_equipment.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual natural gas energy consumption for interior equipment per unit floor area

`out.natural_gas.interior_equipment.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in natural gas energy for the interior equipment end use

`out.natural_gas.interior_equipment.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in natural gas energy for the interior equipment end use on a per area basis

`out.natural_gas.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site natural gas energy consumption

`out.natural_gas.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual natural gas energy consumption for all end uses per unit floor area

`out.natural_gas.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in natural gas energy for the total end use

`out.natural_gas.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in natural gas energy for the total end use on a per area basis

`out.natural_gas.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual service water heating natural gas energy consumption

`out.natural_gas.water_systems.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual natural gas energy consumption for water systems per unit floor area

`out.natural_gas.water_systems.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in natural gas energy for the water systems end use

`out.natural_gas.water_systems.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in natural gas energy for the water systems end use on a per area basis

## out.nox_emissions.*

3 columns whose name starts with `out.nox_emissions.`.

`out.nox_emissions.fuel_oil..nox_kg` (data type: float; units: nox_kg; in_basic_metadata_file: false): annual nitrogen oxides (NOx) emissions from total on-site fuel oil use

`out.nox_emissions.natural_gas..nox_kg` (data type: float; units: nox_kg; in_basic_metadata_file: false): annual nitrogen oxides (NOx) emissions from total on-site natural gas use

`out.nox_emissions.propane..nox_kg` (data type: float; units: nox_kg; in_basic_metadata_file: false): annual nitrogen oxides (NOx) emissions from total on-site propane use

## out.params.*

274 columns whose name starts with `out.params.`.

`out.params.air_system_fan_power_minimum_flow_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Fan power design minimum airflow fraction for air systems

`out.params.air_system_fan_static_pressure..inwc` (data type: float; units: inwc; in_basic_metadata_file: false): Fan static pressure for air systems in inches of water column

`out.params.air_system_fan_total_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Total air system fan efficiency

`out.params.air_system_vav_avg_flow_ratio` (data type: float; units: n/a; in_basic_metadata_file: false): Average airflow ratio across VAV systems

`out.params.area_fraction_with_dcv` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with DCV

`out.params.area_fraction_with_economizer` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with economizer

`out.params.area_fraction_with_heat_recovery` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with heat recovery

`out.params.area_fraction_with_motorized_oa_damper` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with motorized outdoor air damper

`out.params.area_fraction_with_mz_vav_optimization` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with multizone vav optimization

`out.params.area_fraction_with_supply_air_temperature_reset` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with supply air temperature reset

`out.params.area_fraction_with_unoccupied_shutdown` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of floor area served by HVAC with unoccupied shutdown

`out.params.average_cooling_setpoint_max..c` (data type: float; units: c; in_basic_metadata_file: false): Average maximum cooling thermostat setpoint

`out.params.average_cooling_setpoint_min..c` (data type: float; units: c; in_basic_metadata_file: false): Average minimum cooling thermostat setpoint

`out.params.average_heating_setpoint_max..c` (data type: float; units: c; in_basic_metadata_file: false): Average maximum heating thermostat setpoint

`out.params.average_heating_setpoint_min..c` (data type: float; units: c; in_basic_metadata_file: false): Average minimum heating thermostat setpoint

`out.params.average_outdoor_air_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Average outdoor air ventilation fraction

`out.params.average_roof_absorptance` (data type: float; units: n/a; in_basic_metadata_file: false): Average roof absorptance

`out.params.average_roof_u_value..btu_per_ft2_f_hr` (data type: float; units: btu_per_ft2_f_hr; in_basic_metadata_file: false): Average roof u-value

`out.params.average_wall_u_value..btu_per_ft2_f_hr` (data type: float; units: btu_per_ft2_f_hr; in_basic_metadata_file: false): Average exterior wall u-value

`out.params.average_window_shgc` (data type: float; units: n/a; in_basic_metadata_file: false): Solar heat gain coefficient of windows

`out.params.average_window_u_value..btu_per_ft2_f_hr` (data type: float; units: btu_per_ft2_f_hr; in_basic_metadata_file: false): Average window U-value

`out.params.average_window_vlt` (data type: float; units: n/a; in_basic_metadata_file: false): Average glazing visible transmittance

`out.params.battery_capacity_kwh..kwh` (data type: float; units: kwh; in_basic_metadata_file: true): Total energy capacity of battery storage. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.battery_max_charge_kw..kw` (data type: float; units: kw; in_basic_metadata_file: true): Total max charge power of battery. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.battery_max_discharge_kw..kw` (data type: float; units: kw; in_basic_metadata_file: true): Total max discharge power of battery. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.boiler_average_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Load weighted average thermal efficiency

`out.params.boiler_cap_weight_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Capacity weighted nominal thermal efficiency

`out.params.boiler_capacity..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of boiler capacity

`out.params.boiler_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total boiler electric use

`out.params.boiler_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Total boiler gas use

`out.params.boiler_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total boiler heating load served

`out.params.boiler_load_weight_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Load weighted nominal thermal efficiency

`out.params.boiler_other_fuel..j` (data type: float; units: j; in_basic_metadata_file: false): Total boiler other fuel use

`out.params.booster_water_heater_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Electric energy use by booster water heaters

`out.params.booster_water_heater_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Gas energy use by booster water heaters. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.broiler_fuel_type` (data type: string; units: n/a; in_basic_metadata_file: false): Fuel type of broilers
Allowable enumerations: `Electric|Gas`

`out.params.building_fraction_cooled` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of building that is served by a cooling system

`out.params.building_fraction_heated` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of building that is served by a heating system

`out.params.cdd50f` (data type: float; units: n/a; in_basic_metadata_file: false): Cooling degree days with a 50F base

`out.params.cdd65f` (data type: float; units: n/a; in_basic_metadata_file: false): Cooling degree days with a 65F base

`out.params.chiller_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Annual average COP, weighted by load

`out.params.chiller_capacity..tons` (data type: float; units: tons; in_basic_metadata_file: false): Sum of chiller capacity

`out.params.cooling_equipment_capacity..tons` (data type: float; units: tons; in_basic_metadata_file: false): Sum of cooling equipment capacity

`out.params.cooling_tower_water_use..m3` (data type: float; units: m3; in_basic_metadata_file: false): Total water use from cooling towers including evaporation, drift, and blowdown

`out.params.daylight_control_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of building lighting by floor area that is controlled by daylight sensors. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.design_chiller_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of chiller

`out.params.design_outdoor_air_flow_rate..m3_per_m2_s` (data type: float; units: m3_per_m2_s; in_basic_metadata_file: false): Design outdoor air ventilation flow rate for air systems

`out.params.dining_type` (data type: string; units: n/a; in_basic_metadata_file: false): Type of dining facility
Allowable enumerations: `Burger A|Burger B|Cafe|Chicken A|Chicken B|Chinese A|Chinese B|Cookie|Dept. Stores|Diner|Donut|Fish A|Fish B|Grills|High School|Hospitals Large|Hospitals Small|Hot Dog|Hotel A|Hotel B|Muffin|None|Pancake|Pizza A|Pizza B|Potato|Pubs/Taverns|Restaurant A|Restaurant B|Restaurant C|Roast Beef|Truck Stop`

`out.params.dx_cooling_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): DX cooling COP during operation averaged across all cooling coils

`out.params.dx_cooling_capacity_tons..tons` (data type: float; units: tons; in_basic_metadata_file: false): Sum of dx cooling capacity

`out.params.dx_cooling_design_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): DX cooling COP at rated conditions averaged across all cooling coils

`out.params.dx_cooling_design_eer2_135_to_240_kbtuh..eer2` (data type: float; units: eer2; in_basic_metadata_file: false): Load-weighted design EER2 (AHRI 210/240-2023) of DX cooling coils for 135-240 kbtuh equipment

`out.params.dx_cooling_design_eer2_240_to_760_kbtuh..eer2` (data type: float; units: eer2; in_basic_metadata_file: false): Load-weighted design EER2 (AHRI 210/240-2023) of DX cooling coils for 240-760 kbtuh equipment

`out.params.dx_cooling_design_eer2_65_to_135_kbtuh..eer2` (data type: float; units: eer2; in_basic_metadata_file: false): Load-weighted design EER2 (AHRI 210/240-2023) of DX cooling coils for 65-135 kbtuh equipment

`out.params.dx_cooling_design_eer2_760_plus_kbtuh..eer2` (data type: float; units: eer2; in_basic_metadata_file: false): Load-weighted design EER2 (AHRI 210/240-2023) of DX cooling coils for 760 plus kbtuh equipment

`out.params.dx_cooling_design_ieer_135_to_240_kbtuh..ieer` (data type: float; units: ieer; in_basic_metadata_file: false): Load-weighted design IEER (AHRI 340/360-2022, EnergyPlus 2023 ratings table) of DX cooling coils for 135-240 kbtuh equipment

`out.params.dx_cooling_design_ieer_240_to_760_kbtuh..ieer` (data type: float; units: ieer; in_basic_metadata_file: false): Load-weighted design IEER (AHRI 340/360-2022, EnergyPlus 2023 ratings table) of DX cooling coils for 240-760 kbtuh equipment

`out.params.dx_cooling_design_ieer_65_to_135_kbtuh..ieer` (data type: float; units: ieer; in_basic_metadata_file: false): Load-weighted design IEER (AHRI 340/360-2022, EnergyPlus 2023 ratings table) of DX cooling coils for 65-135 kbtuh equipment

`out.params.dx_cooling_design_ieer_760_plus_kbtuh..ieer` (data type: float; units: ieer; in_basic_metadata_file: false): Load-weighted design IEER (AHRI 340/360-2022, EnergyPlus 2023 ratings table) of DX cooling coils for 760 plus kbtuh equipment

`out.params.dx_cooling_design_seer2_0_to_30_kbtuh..seer2` (data type: float; units: seer2; in_basic_metadata_file: false): Load-weighted design SEER2 (AHRI 210/240-2023) of DX cooling coils for 0-30 kbtuh equipment

`out.params.dx_cooling_design_seer2_30_to_65_kbtuh..seer2` (data type: float; units: seer2; in_basic_metadata_file: false): Load-weighted design SEER2 (AHRI 210/240-2023) of DX cooling coils for 30-65 kbtuh equipment

`out.params.dx_cooling_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx cooling equipment electric use

`out.params.dx_cooling_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx cooling equipment cooling load served

`out.params.dx_heating_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Average dx heating cop

`out.params.dx_heating_average_minimum_operating_temperature..c` (data type: float; units: c; in_basic_metadata_file: false): Average minimum operating temperature of DX heating coils

`out.params.dx_heating_average_total_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Annual average COP of DX heating equipment including supplemental heating and defrost energy, weighted by total dx heating and supplemental heating load

`out.params.dx_heating_capacity_at_0f..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating capacity at 0F

`out.params.dx_heating_capacity_at_17f..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating capacity at 17F

`out.params.dx_heating_capacity_at_5f..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating capacity at 5F

`out.params.dx_heating_capacity_at_rated..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating capacity

`out.params.dx_heating_defrost_energy..kbtu` (data type: float; units: kbtu; in_basic_metadata_file: false): Sum of defrost energy use of a dx heating coil

`out.params.dx_heating_design_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils

`out.params.dx_heating_design_cop_0f..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils at 0F

`out.params.dx_heating_design_cop_135_to_240_kbtuh..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils for 135-240 kbtuh equipment

`out.params.dx_heating_design_cop_17f..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils at 17F

`out.params.dx_heating_design_cop_240_plus_kbtuh..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils for 240 plus kbtuh equipment

`out.params.dx_heating_design_cop_5f..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils at 5F

`out.params.dx_heating_design_cop_65_to_135_kbtuh..cop` (data type: float; units: cop; in_basic_metadata_file: false): Design cop of dx heating coils for 65-135 kbtuh equipment

`out.params.dx_heating_design_hspf2_0_to_30_kbtuh..hspf2` (data type: float; units: hspf2; in_basic_metadata_file: false): Load-weighted design HSPF2 (AHRI 210/240-2023) of DX heating coils for 0-30 kbtuh equipment

`out.params.dx_heating_design_hspf2_30_to_65_kbtuh..hspf2` (data type: float; units: hspf2; in_basic_metadata_file: false): Load-weighted design HSPF2 (AHRI 210/240-2023) of DX heating coils for 30-65 kbtuh equipment

`out.params.dx_heating_fraction_electric_defrost` (data type: float; units: n/a; in_basic_metadata_file: false): Defrost electric energy divided by the sum of supplemental coil electric energy, defrost electric energy, and dx coil electric energy

`out.params.dx_heating_fraction_electric_supplemental` (data type: float; units: n/a; in_basic_metadata_file: false): Supplemental coil electric energy divided by the sum of supplemental coil electric energy, defrost electric energy, and dx coil electric energy

`out.params.dx_heating_fraction_supplemental` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of dx heating system load met by associated supplemental coil

`out.params.dx_heating_hours_below_minus_20f..hr` (data type: float; units: hr; in_basic_metadata_file: false): Number of hours with an outdoor air temperature below -20F

`out.params.dx_heating_ratio_defrost` (data type: float; units: n/a; in_basic_metadata_file: false): Ratio of defrost energy use to total heating load of dx heating system

`out.params.dx_heating_supplemental_capacity..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating supplemental capacity

`out.params.dx_heating_supplemental_capacity_electric..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating supplemental capacity electric

`out.params.dx_heating_supplemental_capacity_gas..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of dx heating supplemental capacity gas. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.dx_heating_total_dx_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment electric use, excluding supplemental heating

`out.params.dx_heating_total_dx_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment heating load served, excluding supplemental heating

`out.params.dx_heating_total_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment heating load served, including supplemental heating

`out.params.dx_heating_total_supplemental_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment supplemental electric use

`out.params.dx_heating_total_supplemental_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment supplemental gas use. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.dx_heating_total_supplemental_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment supplemental load served

`out.params.dx_heating_total_supplemental_load_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment supplemental load served by electric

`out.params.dx_heating_total_supplemental_load_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Total dx heating equipment supplemental load served by gas. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.economizer_control_type` (data type: string; units: n/a; in_basic_metadata_file: false): Most prevalent economizer control type by total annual airflow
Allowable enumerations: `DifferentialDryBulb|DifferentialEnthalpy|FixedDryBulb|NoEconomizer`

`out.params.economizer_high_limit_enthalpy..j_per_kg` (data type: float; units: j_per_kg; in_basic_metadata_file: false): Average economizer high limit enthalpy, weighted by total annual airflow

`out.params.economizer_high_limit_temperature..c` (data type: float; units: c; in_basic_metadata_file: false): Average economizer high limit temperature, weighted by total annual airflow

`out.params.elevator_energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Annual energy consumption of elevators

`out.params.ext_roof_area..m2` (data type: float; units: m2; in_basic_metadata_file: false): Area of surfaces with surface type 'RoofCeiling' and 'Outdoors' boundary condition

`out.params.ext_wall_area..m2` (data type: float; units: m2; in_basic_metadata_file: false): Area of surfaces with surface type 'Wall' and 'Outdoors' boundary condition

`out.params.ext_window_area..m2` (data type: float; units: m2; in_basic_metadata_file: false): Sum window area

`out.params.exterior_lighting_power..w` (data type: float; units: w; in_basic_metadata_file: false): Peak exterior lighting electricity usage

`out.params.fluid_hx_demand_inlet_temp..c` (data type: float; units: c; in_basic_metadata_file: false): Fluid heat exchanger load weighted annual average demand inlet temperature. Set to -999 when the equipment is absent, which includes every baseline model; populated only when an upgrade adds this equipment.

`out.params.fluid_hx_demand_outlet_temp..c` (data type: float; units: c; in_basic_metadata_file: false): Fluid heat exchanger load weighted annual average demand outlet temperature. Set to -999 when the equipment is absent, which includes every baseline model; populated only when an upgrade adds this equipment.

`out.params.fluid_hx_supply_inlet_temp..c` (data type: float; units: c; in_basic_metadata_file: false): Fluid heat exchanger load weighted annual average supply inlet temperature. Set to -999 when the equipment is absent, which includes every baseline model; populated only when an upgrade adds this equipment.

`out.params.fluid_hx_supply_outlet_temp..c` (data type: float; units: c; in_basic_metadata_file: false): Fluid heat exchanger load weighted annual average supply outlet temperature. Set to -999 when the equipment is absent, which includes every baseline model; populated only when an upgrade adds this equipment.

`out.params.fluid_hx_transfer_energy..j` (data type: float; units: j; in_basic_metadata_file: false): Fluid heat exchanger total energy transferred. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.fryer_fuel_type` (data type: string; units: n/a; in_basic_metadata_file: false): Fuel type of fryers
Allowable enumerations: `Electric|Gas`

`out.params.ghx_borehole_depth..ft` (data type: float; units: ft; in_basic_metadata_file: false): Average length of vertical ground heat exchangers, weighted by count. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ghx_flow_rate..ft3_per_min` (data type: float; units: ft3_per_min; in_basic_metadata_file: false): Average design flow rate of vertical ground heat exchangers, weighted by count. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ghx_num_boreholes` (data type: float; units: n/a; in_basic_metadata_file: false): Number of vertical ground heat exchangers. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.griddle_fuel_type` (data type: string; units: n/a; in_basic_metadata_file: false): Fuel type of griddles
Allowable enumerations: `Electric|Gas`

`out.params.hdd50f` (data type: float; units: n/a; in_basic_metadata_file: false): Heating degree days with a 50F base

`out.params.hdd65f` (data type: float; units: n/a; in_basic_metadata_file: false): Heating degree days with a 65F base

`out.params.heating_equipment..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of heating equipment capacity

`out.params.hot_water_loop_boiler_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Heating load provided by boilers divided by total hot water loop heating load

`out.params.hot_water_loop_heat_pump_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Heating load provided by heat pumps divided by total  hot water loop heating load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hot_water_loop_load..j` (data type: float; units: j; in_basic_metadata_file: false): Heating load provided by boilers and heat pumps

`out.params.hot_water_volume..m3` (data type: float; units: m3; in_basic_metadata_file: false): Annual hot water usage by volume

`out.params.hours_above_65f..hr` (data type: float; units: hr; in_basic_metadata_file: false): Number of hours with an outdoor air temperature above 65F

`out.params.hours_below_0f..hr` (data type: float; units: hr; in_basic_metadata_file: false): Number of hours with an outdoor air temperature below 0F

`out.params.hours_below_17f..hr` (data type: float; units: hr; in_basic_metadata_file: false): Number of hours with an outdoor air temperature below 17F

`out.params.hours_below_50f..hr` (data type: float; units: hr; in_basic_metadata_file: false): Number of hours with an outdoor air temperature below 50F

`out.params.hours_below_5f..hr` (data type: float; units: hr; in_basic_metadata_file: false): Number of hours with an outdoor air temperature below 5F

`out.params.hours_cooling_setpoint_not_met..hr` (data type: float; units: hr; in_basic_metadata_file: false): Annual number of hours the building was not meeting the cooling thermostat setpoint tolerance for all of its zones

`out.params.hours_heating_setpoint_not_met..hr` (data type: float; units: hr; in_basic_metadata_file: false): Annual number of hours the building was not meeting the heating thermostat setpoint tolerance for all of its zones

`out.params.hp_water_heater_0_to_40_gal_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heating capacity of heat pump water heaters in the 0 to 40 gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_0_to_40_gal_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Average rated COP of heat pump water heaters in the 0 to 40 gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_0_to_40_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of heat pump water heaters in this volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_40_to_65_gal_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heating capacity of heat pump water heaters in the 40 to 65 gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_40_to_65_gal_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Average rated COP of heat pump water heaters in the 40 to 65 gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_40_to_65_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of heat pump water heaters in this volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_65_to_90_gal_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heating capacity of heat pump water heaters in the 65 to 90 gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_65_to_90_gal_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Average rated COP of heat pump water heaters in the 65 to 90 gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_65_to_90_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of heat pump water heaters in this volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_90_plus_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heating capacity of heat pump water heaters in the 90 plus gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_90_plus_gal_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Average rated COP of heat pump water heaters in the 90 plus gal volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_90_plus_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of heat pump water heaters in this volume range. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_backup_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Energy input to tank. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heat pump water heater capacity, excluding backup coils. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Average heat pump water heater cop, including backup coils. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_heat_pump_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Energy input to heat pump. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_heat_pump_output..j` (data type: float; units: j; in_basic_metadata_file: false): Energy delivered by heat pump. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_tank_output..j` (data type: float; units: j; in_basic_metadata_file: false): Energy delivered by tank. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_total_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Energy input to heat pump and tank. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_total_output..j` (data type: float; units: j; in_basic_metadata_file: false): Energy delivered by heat pump and energy required to maintain setpoint. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of heat pump water heaters. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hp_water_heater_unmet_heat_transfer_demand..j` (data type: float; units: j; in_basic_metadata_file: false): Heat pump water heater tank unmet heat transfer demand. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.hprtu_air_loops_replaced` (data type: float; units: n/a; in_basic_metadata_file: false): Number of air loops in the building whose equipment the upgrade_hvac_add_heat_pump_rtu measure replaced with a heat pump RTU; 0 in the baseline, in upgrades without that measure and where it did not apply

`out.params.hvac_chiller_acc_capacity_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction from total capacity of air cooled chillers

`out.params.hvac_chiller_ecc_capacity_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction from total capacity of evaporatively cooled chillers

`out.params.hvac_chiller_iplv_eer` (data type: float; units: n/a; in_basic_metadata_file: false): Load weighted IPLV EER in IP unit

`out.params.hvac_chiller_wcc_capacity_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction from total capacity of water cooled chillers

`out.params.interior_electric_equipment_eflh..hr` (data type: float; units: hr; in_basic_metadata_file: false): Annual interior electric equipment effective full load hours

`out.params.interior_electric_equipment_power_density..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Interior electric equipment power density

`out.params.interior_lighting_eflh..hr` (data type: float; units: hr; in_basic_metadata_file: false): Annual interior lighting effective full load hours

`out.params.interior_lighting_power_density..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Interior lighting power density

`out.params.internal_mass_area_ratio` (data type: float; units: n/a; in_basic_metadata_file: false): Ratio of internal mass to floor area

`out.params.non_hp_water_heater_0_to_40_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of water heaters in this volume range

`out.params.non_hp_water_heater_40_to_65_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of water heaters in this volume range

`out.params.non_hp_water_heater_65_to_90_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of water heaters in this volume range

`out.params.non_hp_water_heater_90_plus_gal_total_volume..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of water heaters in this volume range

`out.params.non_hp_water_heater_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Electric energy use by non-heat pump water heaters

`out.params.non_hp_water_heater_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Gas energy use by non-heat pump water heaters

`out.params.non_hp_water_heater_other_fuel..j` (data type: float; units: j; in_basic_metadata_file: false): Other fuel energy use by non-heat pump water heaters

`out.params.non_hp_water_heater_total_volume_gal..gal` (data type: float; units: gal; in_basic_metadata_file: false): Combined volume of water heaters

`out.params.non_hp_water_heater_unmet_heat_transfer_demand..j` (data type: float; units: j; in_basic_metadata_file: false): Water heater unmet heat transfer demand

`out.params.num_air_loops` (data type: float; units: n/a; in_basic_metadata_file: false): Number of air loops in the model

`out.params.num_air_loops_dcv` (data type: float; units: n/a; in_basic_metadata_file: false): Number of air loops in the model with dcv

`out.params.num_air_loops_economizer` (data type: float; units: n/a; in_basic_metadata_file: false): Number of air loops in the model with economizer

`out.params.num_air_loops_heat_recovery` (data type: float; units: n/a; in_basic_metadata_file: false): Number of air loops in the model with heat recovery

`out.params.num_broilers` (data type: float; units: n/a; in_basic_metadata_file: false): Number of cooking broilers

`out.params.num_errors` (data type: float; units: n/a; in_basic_metadata_file: false): Count of model EnergyPlus errors

`out.params.num_fryers` (data type: float; units: n/a; in_basic_metadata_file: false): Number of cooking fryers

`out.params.num_griddles` (data type: float; units: n/a; in_basic_metadata_file: false): Number of cooking griddles

`out.params.num_ovens` (data type: float; units: n/a; in_basic_metadata_file: false): Number of cooking ovens

`out.params.num_ranges` (data type: float; units: n/a; in_basic_metadata_file: false): Number of cooking ranges

`out.params.num_steamers` (data type: float; units: n/a; in_basic_metadata_file: false): Number of cooking steamers

`out.params.num_warnings` (data type: float; units: n/a; in_basic_metadata_file: false): Count of model EnergyPlus warnings

`out.params.number_of_spaces` (data type: integer; units: n/a; in_basic_metadata_file: false): Number of Space objects in the building energy model, including space multipliers

`out.params.number_of_surfaces` (data type: integer; units: n/a; in_basic_metadata_file: false): Number of Surface objects in the building energy model

`out.params.number_of_zones` (data type: integer; units: n/a; in_basic_metadata_file: false): Number of ThermalZone objects in the building energy model, including zone multipliers

`out.params.occupant_density_ppl_per_m_2..people_per_m2` (data type: float; units: people_per_m2; in_basic_metadata_file: false): Occupant density, people per unit area

`out.params.occupant_eflh..hr` (data type: float; units: hr; in_basic_metadata_file: false): Effective full load hours of occupants

`out.params.oven_fuel_type` (data type: string; units: n/a; in_basic_metadata_file: false): Fuel type of oven
Allowable enumerations: `Electric|Gas`

`out.params.primary_gas_coil_average_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Capacity weighted nominal thermal efficiency of primary gas equipment

`out.params.primary_gas_coil_capacity..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of primary gas coil capacity

`out.params.pump_count_hvac_const_spd` (data type: integer; units: n/a; in_basic_metadata_file: false): Total count of constant speed pumps in HVAC systems

`out.params.pump_count_hvac_var_spd` (data type: integer; units: n/a; in_basic_metadata_file: false): Total count of variable speed pumps in HVAC systems

`out.params.pump_count_swh_const_spd` (data type: integer; units: n/a; in_basic_metadata_file: false): Total count of constant speed pumps in SWH systems

`out.params.pump_count_swh_var_spd` (data type: integer; units: n/a; in_basic_metadata_file: false): Total count of variable speed pumps in SWH systems

`out.params.pump_flow_weighted_avg_motor_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Rated flow weighted average motor efficiency of pumps

`out.params.pump_flow_weighted_avg_motor_efficiency_const_spd` (data type: float; units: n/a; in_basic_metadata_file: false): Rated flow weighted average motor efficiency of constant speed pumps

`out.params.pump_flow_weighted_avg_motor_efficiency_var_spd` (data type: float; units: n/a; in_basic_metadata_file: false): Rated flow weighted average motor efficiency of variable speed pumps

`out.params.pump_total_constant_speed_pump_power_w..w` (data type: float; units: w; in_basic_metadata_file: false): Total power of constant speed pumps in W

`out.params.pump_total_variable_speed_pump_power_w..w` (data type: float; units: w; in_basic_metadata_file: false): Total power of variable speed pumps in W

`out.params.pv_system_size..kw` (data type: float; units: kw; in_basic_metadata_file: true): Total photovoltaic design capacity in kW. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.range_fuel_type` (data type: string; units: n/a; in_basic_metadata_file: false): Fuel type of ranges
Allowable enumerations: `Electric|Gas`

`out.params.refrigeration_low_temp_case_defrost_energy..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electric energy use for low temperature refrigerated case defrost

`out.params.refrigeration_low_temp_walkin_defrost_energy..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electric energy use for low temperature refrigerated walk-in defrost

`out.params.refrigeration_med_temp_case_defrost_energy..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electric energy use for medium temperature refrigerated case defrost

`out.params.refrigeration_med_temp_walkin_defrost_energy..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Electric energy use for medium temperature refrigerated walk-in defrost

`out.params.smallest_space_floor_area..m2` (data type: float; units: m2; in_basic_metadata_file: false): Smallest Space by floor area in the building energy model

`out.params.steamer_fuel_type` (data type: string; units: n/a; in_basic_metadata_file: false): Fuel type of steamers
Allowable enumerations: `Electric|Gas`

`out.params.supplemental_gas_coil_average_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Capacity weighted nominal thermal efficiency of supplemental gas equipment. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.supplemental_gas_coil_capacity..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Sum of supplemental gas coil capacity. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.unitary_sys_cycling_excess_electricity_cooling_pcnt` (data type: float; units: n/a; in_basic_metadata_file: false): Excess electricity used for cycling during cooling operation. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.unitary_sys_cycling_excess_electricity_heating_pcnt` (data type: float; units: n/a; in_basic_metadata_file: false): Excess electricity used for cycling during heating operation. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.unitary_sys_cycling_ratio_cooling` (data type: float; units: n/a; in_basic_metadata_file: false): Weighted average unitary system cycling ratio for cooling operation. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.unitary_sys_cycling_ratio_heating` (data type: float; units: n/a; in_basic_metadata_file: false): Weighted average unitary system cycling ratio for heating operation. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_area_average_indoor_unit_cooling_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Average cooling capacity of VRF indoor units, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_area_average_indoor_unit_heating_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Average heating capacity of VRF indoor units, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_average_line_height..m` (data type: float; units: m; in_basic_metadata_file: false): Average line height of VRF systems, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_average_line_length..m` (data type: float; units: m; in_basic_metadata_file: false): Average line length of VRF systems, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_average_num_compressors` (data type: float; units: n/a; in_basic_metadata_file: false): Average number of compressors per outdoor unit, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_average_outdoor_unit_cooling_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Average cooling capacity of VRF outdoor units, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_average_outdoor_unit_heating_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Average heating capacity of VRF outdoor units, weighted by area served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_cooling_average_cop` (data type: float; units: n/a; in_basic_metadata_file: false): Annual average COP of VRF cooling equipment, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_cooling_design_cop` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF cooling equipment, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_cooling_design_cop_110f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF cooling equipment at 110F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_cooling_design_cop_35f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF cooling equipment at 35F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_cooling_design_cop_60f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF cooling equipment at 60F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_cooling_design_cop_85f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF cooling equipment at 85F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_average_cop` (data type: float; units: n/a; in_basic_metadata_file: false): Annual average COP of VRF heating equipment, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_average_total_cop` (data type: float; units: n/a; in_basic_metadata_file: false): Annual average COP of VRF heating equipment including defrost energy and crankcase heating, weighted by total VRF heating load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_design_cop` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF heating equipment, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_design_cop_0f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF heating equipment at 0F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_design_cop_20f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF heating equipment at 20F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_design_cop_40f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF heating equipment at 40F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_design_cop_minus22f` (data type: float; units: n/a; in_basic_metadata_file: false): Design COP of VRF heating equipment at -22F, weighted by load. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_fraction_supplemental` (data type: float; units: n/a; in_basic_metadata_file: false): Fraction of total heating load supplied by VRF heating equipment supplemental coils. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_total_supplemental_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total VRF heating equipment supplemental coil electric use. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_total_supplemental_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Total VRF heating equipment supplemental coil gas use. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_total_supplemental_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total heating load supplied by VRF heating equipment supplemental coils. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_total_supplemental_load_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total heating load supplied by VRF heating equipment supplemental electric coils. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_heating_total_supplemental_load_gas..j` (data type: float; units: j; in_basic_metadata_file: false): Total heating load supplied by VRF heating equipment supplemental gas coils. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_temperature_type` (data type: string; units: n/a; in_basic_metadata_file: false): Outdoor temperature type used for VRF heating eir performance curves, either drybulb or wetbulb. Blank in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_cooling_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total cooling load served by VRF equipment. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_heat_recovery..j` (data type: float; units: j; in_basic_metadata_file: false): Total heat recovery of VRF equipment. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_heating_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total heating load served by VRF equipment. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_indoor_unit_cooling_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined cooling capacity of VRF indoor units. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_indoor_unit_heating_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heating capacity of VRF indoor units. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_outdoor_unit_cooling_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined cooling capacity of VRF outdoor units. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.vrf_total_outdoor_unit_heating_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Combined heating capacity of VRF outdoor units. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.wa_hp_cooling_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Water to air heat pump annual average cooling COP, weighted by load

`out.params.wa_hp_cooling_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Sum of water to air heat pump cooling capacity

`out.params.wa_hp_cooling_design_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Water to air heat pump average design cooling COP, weighted by load

`out.params.wa_hp_cooling_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to air heat pump cooling electric use

`out.params.wa_hp_cooling_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to air heat pump cooling load served

`out.params.wa_hp_heating_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Water to air heat pump annual average heating COP, weighted by load

`out.params.wa_hp_heating_capacity..w` (data type: float; units: w; in_basic_metadata_file: false): Sum of water to air heat pump heating capacity

`out.params.wa_hp_heating_design_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Water to air heat pump average design heating COP, weighted by load

`out.params.wa_hp_heating_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to air heat pump heating electric use

`out.params.wa_hp_heating_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to air heat pump heating load served

`out.params.window_to_wall_ratio` (data type: float; units: n/a; in_basic_metadata_file: false): Ratio of window area to exterior facade area

`out.params.ww_hp_cooling_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Load weighted average water to water heat pump cop for cooling. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_cooling_cap_weight_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Capacity weighted water to water heat pump reference cop for cooling. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_cooling_capacity..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Capacity of all water to water heat pumps for cooling. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_cooling_load_weight_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Load weighted water to water heat pump reference cop for cooling. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_cooling_source_inlet_temp..c` (data type: float; units: c; in_basic_metadata_file: false): Water to water heat pump cooling load weighted annual average source inlet temperature. Set to -999 when the equipment is absent, which includes every baseline model; populated only when an upgrade adds this equipment.

`out.params.ww_hp_cooling_total_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to water heat pump electric use for cooling. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_cooling_total_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to water heat pump cooling load served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_average_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Load weighted average water to water heat pump cop for heating. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_cap_weight_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Capacity weighted water to water heat pump reference cop for heating. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_capacity..kbtu_per_hr` (data type: float; units: kbtu_per_hr; in_basic_metadata_file: false): Capacity of all water to water heat pumps for heating. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_load_weight_cop..cop` (data type: float; units: cop; in_basic_metadata_file: false): Load weighted water to water heat pump reference cop for heating. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_source_inlet_temp..c` (data type: float; units: c; in_basic_metadata_file: false): Water to water heat pump heating load weighted annual average source inlet temperature. Set to -999 when the equipment is absent, which includes every baseline model; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_total_electric..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to water heat pump electric use for heating. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.ww_hp_heating_total_load..j` (data type: float; units: j; in_basic_metadata_file: false): Total water to water heat pump heating load served. Zero in the baseline; populated only when an upgrade adds this equipment.

`out.params.zone_hvac_fan_power_minimum_flow_fraction` (data type: float; units: n/a; in_basic_metadata_file: false): Fan power minimum flow fraction for zone hvac equipment

`out.params.zone_hvac_fan_static_pressure..inwc` (data type: float; units: inwc; in_basic_metadata_file: false): Fan static pressure in inches of water column for zone hvac equipment

`out.params.zone_hvac_fan_total_efficiency` (data type: float; units: n/a; in_basic_metadata_file: false): Fan total efficiency for zone hvac equipment

## out.pm_emissions.*

3 columns whose name starts with `out.pm_emissions.`.

`out.pm_emissions.fuel_oil..pm_kg` (data type: float; units: pm_kg; in_basic_metadata_file: false): Annual particulate matter (PM) emissions from total on-site fuel oil use

`out.pm_emissions.natural_gas..pm_kg` (data type: float; units: pm_kg; in_basic_metadata_file: false): Annual particulate matter (PM) emissions from total on-site natural gas use

`out.pm_emissions.propane..pm_kg` (data type: float; units: pm_kg; in_basic_metadata_file: false): Annual particulate matter (PM) emissions from total on-site propane use

## out.propane.*

13 columns whose name starts with `out.propane.`.

`out.propane.generators.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual generator energy consumption for propane

`out.propane.heating.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual heating energy consumption for propane

`out.propane.heating.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual propane energy consumption for heating per unit floor area

`out.propane.heating.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in propane energy for the heating end use

`out.propane.heating.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in propane energy for the heating end use on a per area basis

`out.propane.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site energy consumption for propane

`out.propane.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual propane energy consumption for all end uses per unit floor area

`out.propane.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in propane energy for the total end use

`out.propane.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in propane energy for the total end use on a per area basis

`out.propane.water_systems.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual service water heating energy consumption for propane

`out.propane.water_systems.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual propane energy consumption for water systems per unit floor area

`out.propane.water_systems.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in propane energy for the water systems end use

`out.propane.water_systems.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in propane energy for the water systems end use on a per area basis

## out.qoi.*

75 columns whose name starts with `out.qoi.`.

`out.qoi.maximum_daily_peak_apr..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during April

`out.qoi.maximum_daily_peak_aug..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during August

`out.qoi.maximum_daily_peak_dec..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during December

`out.qoi.maximum_daily_peak_feb..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during February

`out.qoi.maximum_daily_peak_jan..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during January

`out.qoi.maximum_daily_peak_jul..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during July

`out.qoi.maximum_daily_peak_jun..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during June

`out.qoi.maximum_daily_peak_mar..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during March

`out.qoi.maximum_daily_peak_may..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during May

`out.qoi.maximum_daily_peak_nov..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during November

`out.qoi.maximum_daily_peak_oct..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during October

`out.qoi.maximum_daily_peak_sep..kw` (data type: float; units: kw; in_basic_metadata_file: false): Maximum hourly daily electric load peak during September

`out.qoi.maximum_daily_timing_shoulder_hour..hr` (data type: float; units: hr; in_basic_metadata_file: false): Hour of average maximum daily electric load during shoulder season

`out.qoi.maximum_daily_timing_summer_hour..hr` (data type: float; units: hr; in_basic_metadata_file: false): Hour of average maximum daily electric load during summer

`out.qoi.maximum_daily_timing_winter_hour..hr` (data type: float; units: hr; in_basic_metadata_file: false): Hour of average maximum daily electric load during winter

`out.qoi.maximum_daily_use_shoulder..kw` (data type: float; units: kw; in_basic_metadata_file: false): Average hourly maximum daily electric load during shoulder season

`out.qoi.maximum_daily_use_shoulder_intensity..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Average hourly maximum daily electric load during shoulder season on an area normalized basis

`out.qoi.maximum_daily_use_summer..kw` (data type: float; units: kw; in_basic_metadata_file: false): Average hourly maximum daily electric load during summer

`out.qoi.maximum_daily_use_summer_intensity..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Average hourly maximum daily electric load during summer on an area normalized basis

`out.qoi.maximum_daily_use_winter..kw` (data type: float; units: kw; in_basic_metadata_file: false): Average hourly maximum daily electric load during winter

`out.qoi.maximum_daily_use_winter_intensity..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Average hourly maximum daily electric load during winter on an area normalized basis

`out.qoi.mean_daily_peak_apr..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during April

`out.qoi.mean_daily_peak_aug..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during August

`out.qoi.mean_daily_peak_dec..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during December

`out.qoi.mean_daily_peak_feb..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during February

`out.qoi.mean_daily_peak_grid_peak_apr..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in April

`out.qoi.mean_daily_peak_grid_peak_aug..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in August

`out.qoi.mean_daily_peak_grid_peak_dec..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in December

`out.qoi.mean_daily_peak_grid_peak_feb..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in February

`out.qoi.mean_daily_peak_grid_peak_jan..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in January

`out.qoi.mean_daily_peak_grid_peak_jul..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in July

`out.qoi.mean_daily_peak_grid_peak_jun..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in June

`out.qoi.mean_daily_peak_grid_peak_mar..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in March

`out.qoi.mean_daily_peak_grid_peak_may..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in May

`out.qoi.mean_daily_peak_grid_peak_nov..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in November

`out.qoi.mean_daily_peak_grid_peak_oct..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in October

`out.qoi.mean_daily_peak_grid_peak_sep..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak in September

`out.qoi.mean_daily_peak_grid_window_apr..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in April

`out.qoi.mean_daily_peak_grid_window_aug..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in August

`out.qoi.mean_daily_peak_grid_window_dec..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in December

`out.qoi.mean_daily_peak_grid_window_feb..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in February

`out.qoi.mean_daily_peak_grid_window_jan..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in January

`out.qoi.mean_daily_peak_grid_window_jul..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in July

`out.qoi.mean_daily_peak_grid_window_jun..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in June

`out.qoi.mean_daily_peak_grid_window_mar..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in March

`out.qoi.mean_daily_peak_grid_window_may..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in May

`out.qoi.mean_daily_peak_grid_window_nov..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in November

`out.qoi.mean_daily_peak_grid_window_oct..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in October

`out.qoi.mean_daily_peak_grid_window_sep..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during grid peak window in September

`out.qoi.mean_daily_peak_jan..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during January

`out.qoi.mean_daily_peak_jul..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during July

`out.qoi.mean_daily_peak_jun..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during June

`out.qoi.mean_daily_peak_mar..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during March

`out.qoi.mean_daily_peak_may..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during May

`out.qoi.mean_daily_peak_nov..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during November

`out.qoi.mean_daily_peak_oct..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during October

`out.qoi.mean_daily_peak_sep..kw` (data type: float; units: kw; in_basic_metadata_file: false): Mean hourly daily electric load peak during September

`out.qoi.median_daily_peak_apr..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during April

`out.qoi.median_daily_peak_aug..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during August

`out.qoi.median_daily_peak_dec..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during December

`out.qoi.median_daily_peak_feb..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during February

`out.qoi.median_daily_peak_jan..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during January

`out.qoi.median_daily_peak_jul..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during July

`out.qoi.median_daily_peak_jun..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during June

`out.qoi.median_daily_peak_mar..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during March

`out.qoi.median_daily_peak_may..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during May

`out.qoi.median_daily_peak_nov..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during November

`out.qoi.median_daily_peak_oct..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during October

`out.qoi.median_daily_peak_sep..kw` (data type: float; units: kw; in_basic_metadata_file: false): Median hourly daily electric load peak during September

`out.qoi.minimum_daily_use_shoulder..kw` (data type: float; units: kw; in_basic_metadata_file: false): Average hourly minimum daily electric load during shoulder season

`out.qoi.minimum_daily_use_shoulder_intensity..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Average hourly minimum daily electric load during shoulder season on an area normalized basis

`out.qoi.minimum_daily_use_summer..kw` (data type: float; units: kw; in_basic_metadata_file: false): Average hourly minimum daily electric load during summer

`out.qoi.minimum_daily_use_summer_intensity..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Average hourly minimum daily electric load during summer on an area normalized basis

`out.qoi.minimum_daily_use_winter..kw` (data type: float; units: kw; in_basic_metadata_file: false): Average hourly minimum daily electric load during winter

`out.qoi.minimum_daily_use_winter_intensity..w_per_ft2` (data type: float; units: w_per_ft2; in_basic_metadata_file: false): Average hourly minimum daily electric load during winter on an area normalized basis

## out.site_energy.*

8 columns whose name starts with `out.site_energy.`.

`out.site_energy.net.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Annual net energy consumption in million BTUs

`out.site_energy.net.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: true): Building annual total site energy energy consumption for all end uses net of on-site generation per unit floor area

`out.site_energy.net.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in net site energy energy

`out.site_energy.net.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in net site energy energy on a per area basis

`out.site_energy.total.energy_consumption..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual total site energy consumption

`out.site_energy.total.energy_consumption_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: true): Building annual total site energy energy consumption for all end uses per unit floor area

`out.site_energy.total.energy_savings..kwh` (data type: float; units: kwh; in_basic_metadata_file: false): Building annual saving in site energy energy for the total end use

`out.site_energy.total.energy_savings_intensity..kwh_per_ft2` (data type: float; units: kwh_per_ft2; in_basic_metadata_file: false): Building annual saving in site energy energy for the total end use on a per area basis

## out.so2_emissions.*

3 columns whose name starts with `out.so2_emissions.`.

`out.so2_emissions.fuel_oil..so2_kg` (data type: float; units: so2_kg; in_basic_metadata_file: false): annual sulfur dioxide emissions from total on-site fuel oil use

`out.so2_emissions.natural_gas..so2_kg` (data type: float; units: so2_kg; in_basic_metadata_file: false): annual sulfur dioxide emissions from total on-site natural gas use

`out.so2_emissions.propane..so2_kg` (data type: float; units: so2_kg; in_basic_metadata_file: false): annual sulfur dioxide emissions from total on-site propane use

## out.utility_bills.*

117 columns whose name starts with `out.utility_bills.`.

`out.utility_bills.electricity_bill_max..usd` (data type: float; units: usd; in_basic_metadata_file: false): Maximum utility bill result for applicable utility rates. If no utility ID or applicable rates found this is same as state average rate bill.

`out.utility_bills.electricity_bill_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the maximum applicable electricity rate for the model.

`out.utility_bills.electricity_bill_max_label` (data type: string; units: n/a; in_basic_metadata_file: false): Maximum applicable utility rate label. If not utility ID or applicable rates found this will be state_average_rate.

`out.utility_bills.electricity_bill_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Mean utility bill result for applicable utility rates. If no utility ID or applicable rates found this is same as state average rate bill.

`out.utility_bills.electricity_bill_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the mean applicable electricity rate for the model.

`out.utility_bills.electricity_bill_median_high..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. If no utility ID or applicable rates found this is same as state average rate bill.

`out.utility_bills.electricity_bill_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or upper middle) applicable electricity rate for the model.

`out.utility_bills.electricity_bill_median_high_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or higher middle) applicable utility rate label. If not utility ID or applicable rates found this will be state_average_rate.

`out.utility_bills.electricity_bill_median_low..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. If no utility ID or applicable rates found this is same as state average rate bill.

`out.utility_bills.electricity_bill_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or lower middle) applicable electricity rate for the model.

`out.utility_bills.electricity_bill_median_low_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or lower middle) applicable utility rate label. If not utility ID or applicable rates found this will be state_average_rate.

`out.utility_bills.electricity_bill_min..usd` (data type: float; units: usd; in_basic_metadata_file: false): Minimum utility bill result for applicable utility rates. If no utility ID or applicable rates found this is same as state average rate bill.

`out.utility_bills.electricity_bill_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the minimum applicable electricity rate for the model.

`out.utility_bills.electricity_bill_min_label` (data type: string; units: n/a; in_basic_metadata_file: false): Minimum applicable utility rate label. If not utility ID or applicable rates found this will be state_average_rate.

`out.utility_bills.electricity_bill_num_bills` (data type: float; units: n/a; in_basic_metadata_file: false): Number of applicable utility rates found for the building. In county and state aggregate files this is the average across the tracts the model represents, weighted by the allocated weights.

`out.utility_bills.electricity_bill_savings_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the maximum applicable-rate electricity total bill versus the baseline, per unit floor area

`out.utility_bills.electricity_bill_savings_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Savings in the mean applicable-rate electricity total bill versus the baseline, per building (2022 USD)

`out.utility_bills.electricity_bill_savings_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the mean applicable-rate electricity total bill versus the baseline, per unit floor area

`out.utility_bills.electricity_bill_savings_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the upper median applicable-rate electricity total bill versus the baseline, per unit floor area

`out.utility_bills.electricity_bill_savings_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the lower median applicable-rate electricity total bill versus the baseline, per unit floor area

`out.utility_bills.electricity_bill_savings_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the minimum applicable-rate electricity total bill versus the baseline, per unit floor area

`out.utility_bills.electricity_bill_savings_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Savings in the electricity bill at the state average rate versus the baseline, per building (2022 USD)

`out.utility_bills.electricity_bill_savings_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the electricity bill at the state average rate versus the baseline, per unit floor area

`out.utility_bills.electricity_bill_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Electricity bill at the state average electricity rate (annual kWh times the state price), 2022 USD

`out.utility_bills.electricity_bill_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the state average electricity rate bill.

`out.utility_bills.electricity_demandcharge_flat_bill_max..usd` (data type: float; units: usd; in_basic_metadata_file: false): Maximum utility bill result for applicable utility rates. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the maximum applicable electricity rate for the model. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_max_label` (data type: string; units: n/a; in_basic_metadata_file: false): Maximum applicable utility rate label. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Mean utility bill result for applicable utility rates. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the mean applicable electricity rate for the model. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_median_high..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or upper middle) applicable electricity rate for the model. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_median_high_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or higher middle) applicable utility rate label. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_median_low..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or lower middle) applicable electricity rate for the model. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_median_low_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or lower middle) applicable utility rate label. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_min..usd` (data type: float; units: usd; in_basic_metadata_file: false): Minimum utility bill result for applicable utility rates. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the minimum applicable electricity rate for the model. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_min_label` (data type: string; units: n/a; in_basic_metadata_file: false): Minimum applicable utility rate label. Demand charge cost only.

`out.utility_bills.electricity_demandcharge_flat_bill_savings_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the maximum applicable-rate electricity flat demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_flat_bill_savings_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the mean applicable-rate electricity flat demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_flat_bill_savings_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the upper median applicable-rate electricity flat demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_flat_bill_savings_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the lower median applicable-rate electricity flat demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_flat_bill_savings_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the minimum applicable-rate electricity flat demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_tou_bill_max..usd` (data type: float; units: usd; in_basic_metadata_file: false): Maximum utility bill result for applicable utility rates. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the maximum applicable electricity rate for the model. TOU rate charge cost only.

`out.utility_bills.electricity_demandcharge_tou_bill_max_label` (data type: string; units: n/a; in_basic_metadata_file: false): Maximum applicable utility rate label. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Mean utility bill result for applicable utility rates. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the mean applicable electricity rate for the model. TOU rate charge cost only.

`out.utility_bills.electricity_demandcharge_tou_bill_median_high..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or upper middle) applicable electricity rate for the model. TOU rate charge cost only.

`out.utility_bills.electricity_demandcharge_tou_bill_median_high_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or higher middle) applicable utility rate label. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_median_low..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or lower middle) applicable electricity rate for the model. TOU rate charge cost only.

`out.utility_bills.electricity_demandcharge_tou_bill_median_low_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or lower middle) applicable utility rate label. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_min..usd` (data type: float; units: usd; in_basic_metadata_file: false): Minimum utility bill result for applicable utility rates. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the minimum applicable electricity rate for the model. TOU rate charge cost only.

`out.utility_bills.electricity_demandcharge_tou_bill_min_label` (data type: string; units: n/a; in_basic_metadata_file: false): Minimum applicable utility rate label. TOU rate charge only.

`out.utility_bills.electricity_demandcharge_tou_bill_savings_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the maximum applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_tou_bill_savings_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the mean applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_tou_bill_savings_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the upper median applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_tou_bill_savings_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the lower median applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_demandcharge_tou_bill_savings_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the minimum applicable-rate electricity time-of-use demand charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_energycharge_bill_max..usd` (data type: float; units: usd; in_basic_metadata_file: false): Maximum utility bill result for applicable utility rates. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the maximum applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_max_label` (data type: string; units: n/a; in_basic_metadata_file: false): Maximum applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Mean utility bill result for applicable utility rates. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the mean applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_median_high..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or upper middle) applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_median_high_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or higher middle) applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_median_low..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or lower middle) applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_median_low_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or lower middle) applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_min..usd` (data type: float; units: usd; in_basic_metadata_file: false): Minimum utility bill result for applicable utility rates. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the minimum applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_min_label` (data type: string; units: n/a; in_basic_metadata_file: false): Minimum applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_energycharge_bill_savings_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the maximum applicable-rate electricity energy charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_energycharge_bill_savings_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the mean applicable-rate electricity energy charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_energycharge_bill_savings_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the upper median applicable-rate electricity energy charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_energycharge_bill_savings_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the lower median applicable-rate electricity energy charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_energycharge_bill_savings_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the minimum applicable-rate electricity energy charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_fixedcharge_bill_max..usd` (data type: float; units: usd; in_basic_metadata_file: false): Maximum utility bill result for applicable utility rates. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the maximum applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_max_label` (data type: string; units: n/a; in_basic_metadata_file: false): Maximum applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Mean utility bill result for applicable utility rates. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the mean applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_median_high..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the higher of the two middle values. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or upper middle) applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_median_high_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or higher middle) applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_median_low..usd` (data type: float; units: usd; in_basic_metadata_file: false): Median value of utility bill results for applicable utility rates if number of results is odd, otherwise the lower of the two middle values. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the median (or lower middle) applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_median_low_label` (data type: string; units: n/a; in_basic_metadata_file: false): Median (or lower middle) applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_min..usd` (data type: float; units: usd; in_basic_metadata_file: false): Minimum utility bill result for applicable utility rates. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Electricity bill intensity in 2022 usd/sqft for the minimum applicable electricity rate for the model. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_min_label` (data type: string; units: n/a; in_basic_metadata_file: false): Minimum applicable utility rate label. Energy charge cost only.

`out.utility_bills.electricity_fixedcharge_bill_savings_max_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the maximum applicable-rate electricity fixed charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_fixedcharge_bill_savings_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the mean applicable-rate electricity fixed charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_fixedcharge_bill_savings_median_high_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the upper median applicable-rate electricity fixed charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_fixedcharge_bill_savings_median_low_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the lower median applicable-rate electricity fixed charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.electricity_fixedcharge_bill_savings_min_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the minimum applicable-rate electricity fixed charge portion of the bill versus the baseline, per unit floor area

`out.utility_bills.fuel_oil_bill_savings_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Savings in the fuel oil bill at the state average rate versus the baseline, per building (2022 USD)

`out.utility_bills.fuel_oil_bill_savings_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the fuel oil bill at the state average rate versus the baseline, per unit floor area

`out.utility_bills.fuel_oil_bill_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Fuel oil bill at the state average fuel oil rate, 2022 USD; 0 for a building that uses no fuel oil

`out.utility_bills.fuel_oil_bill_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Fuel oil bill intensity in 2022 usd/sqft for the state average fuel oil rate bill.

`out.utility_bills.natural_gas_bill_savings_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Savings in the natural gas bill at the state average rate versus the baseline, per building (2022 USD)

`out.utility_bills.natural_gas_bill_savings_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the natural gas bill at the state average rate versus the baseline, per unit floor area

`out.utility_bills.natural_gas_bill_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Natural gas bill at the state average natural gas rate, 2022 USD; 0 for a building that uses no natural gas

`out.utility_bills.natural_gas_bill_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Natural gas bill intensity in 2022 usd/sqft for the state average natural gas rate bill.

`out.utility_bills.propane_bill_savings_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Savings in the propane bill at the state average rate versus the baseline, per building (2022 USD)

`out.utility_bills.propane_bill_savings_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in the propane bill at the state average rate versus the baseline, per unit floor area

`out.utility_bills.propane_bill_state_average..usd` (data type: float; units: usd; in_basic_metadata_file: false): Propane bill at the state average propane rate, 2022 USD; 0 for a building that uses no propane

`out.utility_bills.propane_bill_state_average_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Propane bill intensity in 2022 usd/sqft for the state average propane rate bill.

`out.utility_bills.total_bill_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Total utility bill for all fuels, 2022 USD: the mean applicable-rate electricity bill plus the natural gas, propane and fuel oil bills

`out.utility_bills.total_bill_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Utility bill intensity for all fuels in 2022 usd/sqft, using mean electricity bill.

`out.utility_bills.total_bill_savings_mean..usd` (data type: float; units: usd; in_basic_metadata_file: false): Savings in the total utility bill for all fuels versus the baseline, per building (2022 USD), using the mean electricity bill

`out.utility_bills.total_bill_savings_mean_intensity..usd_per_ft2` (data type: float; units: usd_per_ft2; in_basic_metadata_file: false): Savings in utility bill intensity for all fuels in 2022 usd/sqft, using mean electricity bill.
