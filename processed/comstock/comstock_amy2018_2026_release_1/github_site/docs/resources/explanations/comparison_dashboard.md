<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/comparison_dashboard.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/comparison_dashboard.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/comparison_dashboard.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# ComStock Comparison Dashboard

**_This explanation applies to ComStock datasets from 2026 Release 1 and later. Earlier releases were published with static comparison plots instead of a dashboard._**

Each ComStock™ release is published with a comparison dashboard: an interactive page that compares the release with two independent references. The 2018 Commercial Buildings Energy Consumption Survey (CBECS) is the reference for annual energy use, floor area, and main heating fuel. Metered electricity data from advanced metering infrastructure (AMI) are the reference for hourly load shapes. The dashboard can also add the previous release to every figure, which shows what changed between releases.

Use the dashboard to judge how well a release represents the part of the building stock you plan to analyze, such as one building type, one fuel, or one region. This page describes where to find the dashboard, what each tab shows, how to read the figures, and what the two references can and cannot tell you.

## Dashboards by Release

The dashboard is in the `comparison_plots` folder of each release on the [OEDI data lake](docs/data.md#open-energy-data-initiative-oedi-data-lake). It is a single HTML file of a few megabytes that opens in a web browser. The file needs no network connection once it is open, so you can also save a copy and open it from your computer. To save a copy, select *Download this page* at the top of the dashboard. The dashboard needs a recent web browser: Chrome or Edge 80 or later, Firefox 113 or later, or Safari 16.4 or later.

| Dataset release | Dashboard | Compared with | Data behind the figures |
|-----------------|-----------|---------------|-------------------------|
| 2026 Release 1 - 2018 Weather | [Comparison dashboard](https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2026/comstock_amy2018_release_1/comparison_plots/comparison_dashboard.html) | CBECS 2018<br>AMI data from nine regions<br>ComStock 2025 Release 3 | [comparison_plots folder](https://data.openei.org/s3_viewer?bucket=oedi-data-lake&prefix=nrel-pds-building-stock%2Fend-use-load-profiles-for-us-building-stock%2F2026%2Fcomstock_amy2018_release_1%2Fcomparison_plots%2F) |

Releases before 2026 Release 1 have no dashboard. Their `comparison_plots` folders hold static plots that compare the release with CBECS 2018.

## What the Dashboard Compares

| Reference | What it is | What it is the reference for |
|-----------|------------|------------------------------|
| CBECS 2018 | The national sample survey of commercial buildings by the U.S. Energy Information Administration (EIA) | Annual energy by fuel and end use, floor area, the distribution of energy use intensity (EUI) across buildings, and main heating fuel |
| AMI data | Hourly electricity readings from utility meters on commercial buildings in nine regions, assembled for the [End-Use Load Profiles project](https://www.nlr.gov/docs/fy22osti/80889.pdf) | Hourly electricity load shapes by building type, season, and day type |
| Previous ComStock release | The release published before the one the dashboard describes | Shows what changed between releases |

Neither reference is complete or exact. CBECS is a survey with sampling error, and the AMI data cover a few counties in each region. Where ComStock and a reference differ, either can be closer to the actual building stock. See [Limits of the References](#limits-of-the-references).

## Tabs

| Tab | What it shows |
|-----|---------------|
| Overview | The national difference from CBECS for electricity, natural gas, site energy, and floor area, with a test of each total and each intensity against the CBECS confidence interval. Then annual energy and floor area by building type |
| Annual vs CBECS | Annual energy by fuel and by end use. Then each fuel by building type, vintage, census division, floor area bin, and climate zone, as a total (TBtu), an intensity (kBtu/ft²·yr), and a floor area (Mft²) |
| Distributions | How EUI varies from building to building, for site energy, electricity, and natural gas |
| Timeseries vs AMI | Hourly electricity load shapes compared with the meters in the same counties, by building type, region, season, and day type |
| Design parameters | The inputs of the model, such as lighting and plug-load power density, ventilation, setpoints, envelope, and fans. Also the main heating fuel compared with CBECS |
| About these comparisons | The references, their limits, the AMI regions and their meter data years, the data sources, and how to download the dashboard and its data |

![Overview tab of the comparison dashboard, with the difference from CBECS for four national metrics and electricity by building type](../../../assets/images/comparison_dashboard_overview.png)

*Figure 1. Example of the Overview tab, from the 2026 Release 1 dashboard*

## How to Read the Figures

### Annual Energy Compared With CBECS

- **% of CBECS** is the ComStock value minus the CBECS value, divided by the CBECS value.
- **Whiskers on the CBECS bars** show the 95% confidence interval of the survey. A total, an intensity, and a floor area each have their own interval. A ComStock bar that ends inside the whiskers agrees with the survey within the precision of the survey. To fade those bars and leave the larger differences visible, select *Dim the bars inside the CBECS 95% confidence interval* in the header.
- **Hatched CBECS bars** are end uses, such as heating, cooling, and lighting. CBECS does not measure end uses. EIA estimates them with engineering models. The fuel totals, which come mainly from the billing records of energy suppliers, are the firmer comparison. Use an end-use difference to find where to investigate. It is not a measured target that ComStock must match.
- **Floor area by building type matches CBECS by design.** The ComStock weights are scaled to the CBECS floor area of each building type. A difference in the total energy of a building type, or of the whole stock, is therefore a difference in energy intensity. Test it with the confidence interval of the intensity. In the other breakdowns, such as vintage or census division, the floor area can differ, so compare the intensity as well as the totals.
- **The interval of an intensity is usually narrower than the interval of a total.** An intensity is energy divided by floor area. A survey sample that has more floor area also has more energy, so part of the sampling error cancels in the ratio. A ComStock value can therefore be inside the interval of a total and outside the interval of the intensity. The Overview tab gives both tests for each fuel.
- **The climate-zone figures show ComStock only**, because the public CBECS data have no climate zone.

![Bar chart of annual consumption by fuel and end use, with hatched CBECS bars and confidence interval whiskers](../../../assets/images/comparison_dashboard_annual_end_use.png)

*Figure 2. Example of annual consumption by fuel and end use on the Annual vs CBECS tab. The hatched CBECS bars are EIA model estimates.*

### Distributions

The Distributions tab compares the spread of EUI across buildings, not only the total.

- Each box spans the 25th to the 75th percentile. The solid line is the median, and the dashed line is the mean. The whiskers end at the 5th and 95th percentiles, and the shaded outline shows the density.
- *Weight by* has two settings. *Buildings* describes a typical building. *Floor area* describes where the floor area and most of the energy are.
- Compare the width of the boxes as well as the medians. If a ComStock box is narrower than the CBECS box, the modeled buildings are more alike than the surveyed buildings.
- A faded box has a sample of fewer than 10 buildings (ComStock models or CBECS survey responses), so its percentiles are uncertain.
- In a breakdown other than building type, each category contains all building types. A difference there can come from the mix of building types as well as from their energy use.

![Box plots of site energy use intensity by building type for CBECS 2018 and ComStock](../../../assets/images/comparison_dashboard_distributions.png)

*Figure 3. Example of the Distributions tab: site energy EUI by building type, weighted by building count*

### Hourly Load Shapes Compared With AMI

With *All building types* selected, the Timeseries vs AMI tab shows two tables. Each has one row for each building type and one column for each AMI region.

- **Base load as a share of peak** is the mean of the three lowest hours of the mean day, as a share of the mean of the three highest hours. Each cell is the ComStock share minus the metered share, in percentage points. A negative value means that the ComStock day is peakier than the metered day. A positive value means that it is flatter. A value further from zero means worse alignment.
- **Share of the day's electricity in different hours than metered** is the share of the day's electricity that must move to other hours to make the two daily shapes the same. 0% means the same shape, and a higher value means worse alignment.

![Table of the difference in base load as a share of peak between ComStock and the meters, by building type and AMI region](../../../assets/images/comparison_dashboard_timeseries_table.png)

*Figure 4. Example of the Timeseries vs AMI tab for all building types: base load as a share of peak, ComStock minus meters*

To see the hourly profiles, select a building type in the header or click a cell in either table. The tab then shows one panel for each season and day type in one region, a load duration curve, and the two load-shape measures for each region, season, and day type.

- The stacked areas are the ComStock end uses, and the dash-dot line is their total.
- The solid line is the metered mean. The thin dashed lines around it are the 80% confidence interval of that mean.
- *Scale* has three settings. *Annual sum = 1* divides each profile by its own annual total, which compares the shape of the day and the spread of use across the seasons. *Day sum = 1* divides each profile by its own daily total, which compares the shape of the day only. *kWh/ft²* keeps the level.

The profiles are normalized by default because the recorded floor area and building type of a metered building are not always reliable. A metered kWh/ft² value can use a different floor area than ComStock. Dividing each profile by its own total removes floor area from the comparison. The *kWh/ft²* setting and the load duration curve keep the level, and with it the uncertainty in the floor area of the metered buildings.

![Six panels of mean hourly electricity for small offices in one AMI region, by season and day type, with ComStock end uses as stacked areas and the metered mean as a line](../../../assets/images/comparison_dashboard_timeseries_profiles.png)

*Figure 5. Example of the Timeseries vs AMI tab for one building type and region: normalized hourly electricity by season and day type*

### Design Parameters

The Design parameters tab describes the inputs of the model. It does not test them. Each value is a weighted mean over the part of the stock that the parameter applies to, and the table names that part and gives its share. The parameters are in groups, such as loads, ventilation and setpoints, fans and pumps, envelope, water heating, and comfort. Each group can be broken down by building type, vintage, census division, state, HVAC system, or climate zone.

The one group that has a reference is *Heating fuel vs CBECS*. It compares the share of heated floor area that each main heating fuel serves, nationally and by census division. A grey value with an asterisk, or an *n=* badge on a region, means that CBECS has too few records in that region for a comparison. It does not mean that ComStock is wrong.

## Working With the Dashboard

- **Building type**, in the header, limits the figures of a tab to one building type.
- **Compare with**, in the header, adds the previous release to every figure. Model inputs and methods change between releases, so a difference between two releases is not always a difference in the building stock. The dashboard links to the release notes and to the README of the release, which describe the changes.
- **Breakdown buttons** above a group of charts change the categories, for example from building type to vintage.
- **Hover** over a box or a table cell to see the values behind it, such as its statistics and its sample size.
- **Full screen**, **Copy**, and **CSV** are at the top right of each chart. *Full screen* enlarges the chart. *Copy* copies the chart as an image. If the browser does not allow the copy, the dashboard saves the image as a PNG file. *CSV* saves the rows of the data file that the chart is drawn from, with the same columns and values.
- **Download this page**, in the header, saves a copy of the dashboard that works without a network connection.
- **Legend entries** on the hourly profiles hide or show an end use or a line.
- **Links keep the view.** The address in the browser records the tab and the selections. Copy the address to share or return to the same view.

## Limits of the References

The About these comparisons tab of each dashboard gives the full description. In summary:

**CBECS 2018**

- CBECS is a sample survey. The 2018 survey data cover 6,436 buildings, with weights that represent about 5.9 million commercial buildings. Every estimate has a confidence interval, and the interval becomes wider when fewer responding buildings are behind the estimate. The intervals can be wide for one building type in one census division.
- Annual consumption comes mainly from the billing records of energy suppliers, and some of the values are imputed. End uses are modeled, not measured.
- CBECS covers buildings over 1,000 ft² that have at least half of their floor area in commercial use. The dashboard uses only the building types that ComStock models. See [Building Types Not Included in ComStock](docs/resources/explanations/building_types_not_included.md).
- The dashboard uses the CBECS public-use microdata. Tabulations from the microdata can differ slightly from the published EIA tables.

**AMI data**

- Each region is a utility or a city and covers one to eight counties, not a whole state. The regions are not a national sample. The ComStock side of each comparison uses the models in the same counties.
- The data are for electricity only.
- The recorded building type and floor area of a metered building are not always reliable. This is why the load shapes are normalized by default.
- The meter data of each region are from one year between 2016 and 2019. ComStock uses 2018 weather. The dashboard applies no weather normalization, so part of a difference can come from the weather.
- A building type is compared in a region only where enough meters report. Some building types therefore have no comparison in some regions.

Because of these limits, read the dashboard as evidence, not as a score. Agreement with both references raises confidence in that part of the model. A difference shows where to look more closely, and local data, such as city benchmarking data, are worth comparing wherever they exist. For how to weigh this evidence for a specific use case, see [Considerations for ComStock Calibration, Validation, and Uncertainty](docs/resources/explanations/comstock_calibration.md). See also [Sample Size Considerations](docs/resources/explanations/sample_size_considerations.md) and [Gas Consumption Underrepresented](docs/resources/explanations/gas_consumption_underrepresented.md).

## Data Behind the Figures

The `comparison_plots` folder of each release also holds the numbers behind every figure, so you can make your own figures or check a value. For the numbers behind one figure, select *CSV* above the figure in the dashboard.

| File | Contents |
|------|----------|
| `comparison_dashboard.html` | The dashboard |
| `data/` | CSV files of the values in the figures: annual energy and floor area against CBECS, EUI distributions and histograms, heating fuel shares, design parameters, and the AMI hourly profiles, load duration curves, load-shape measures, regions, and sample sizes |
| `data_dictionary.tsv` | The type, units, and description of every column of every CSV file |
| `provenance.json` | The published tables that were read, the version of the code, the dates, and a checksum for each file |
| `README.md` | The list of files, how each comparison is calculated, and how to download the files |

The folder does not include the meter data.
