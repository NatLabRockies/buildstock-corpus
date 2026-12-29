<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/comparison_dashboard.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/comparison_dashboard.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/comparison_dashboard.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/explanations/comparison_dashboard.md | section: How to Read the Figures | lines: 45-102 -->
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

