<!-- comstock comstock_amy2018_2026_release_1 | oedi_release | data_dictionary.tsv | status: dataset_file | source_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv?versionId=Iy0ct1p01D4WpoKcRDP3A55Xt12GG282 | publication_url: https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/data_dictionary.tsv | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: oedi_release/data_dictionary.md | section: out.utility_bills.* | lines: 2598-2834 -->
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
