<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_9_hvac.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_9_hvac.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_9_hvac.md | section: Thermostat Set Points | lines: 378-471 -->
## Thermostat Set Points

Thermostat set points, both heating and cooling, dictate the target indoor temperature range for the HVAC system to satisfy. The cooling thermostat set point will set the upper temperature limit, whereas the heating thermostat set point will set the lower temperature limit.

Thermostat schedules are built per thermal zone from the setpoint data of the space types in the zone. Each space type carries a stock heating setpoint, a cooling setpoint, and an unoccupied setback delta for each (Table “Stock thermostat setpoints and unoccupied setback deltas by space type ( F). These are the values a space type carries before any sampled setpoint or setback is applied; a setback delta of zero means the space type holds its setpoint around the clock and never receives a sampled setback. The source column names the building type whose prototype thermostat schedules the record was derived from.”); the setpoint is the temperature the HVAC system must maintain during occupied hours and the setback is the temperature it must maintain during unoccupied hours, with a setback delta of zero meaning the space type holds its setpoint around the clock. The stock values were derived from the thermostat schedules of the prototype building in which each space type is most commonly found, and the record names that building type. The schedule for a zone switches between setpoint and setback at the building’s operating start and end times (Section “Hours of Operation and Occupancy”), so the timing of setbacks aligns with the occupancy schedules; a zone that mixes space types takes the most restrictive setpoint of its space types and the setback temperature that keeps it closest to that setpoint. A minimum deadband between heating and cooling setpoints is enforced on every record, by lowering the heating setpoint where necessary.

The sampled setpoints and setbacks described in the rest of this section enter the model as thermostat overrides on the space types of the building (Section “The Building Specification”), applied before the schedules are built. A sampled setpoint replaces the stock setpoint of every space type that is heated or cooled at all, and a sampled setback delta replaces the stock setback delta of every space type whose stock record carries a setback; a space type that holds one temperature around the clock, such as a hotel guest room, a patient room, or a data center, keeps doing so. Data center space types receive no sampled setpoint or setback. When a sampled heating setpoint lands within 2°F of the cooling setpoint it is lowered to leave a deadband. The building type definitions may also carry thermostat overrides of their own; the hospital definition sets every setback delta to zero, so a hospital never sets back, and the warehouse definition sets the heating setpoint of both storage space types to 61°F. A sampled value takes precedence over a building type’s override for the fields it sets.

### Thermostat Set Points Informed by Building Automation System Data

This section outlines the ComStock thermostat set point assignment methodology for the following building types: full service restaurant, large office, medium office, primary school, quick service restaurant, retail standalone, retail strip mall, secondary school, and small office.

All ComStock building types, excluding hospitals, outpatient, warehouses, and hotels, utilize building automation system (BAS) data to inform distributions of thermostat set points. The methodology behind this approach is described in this section. The intent is to include heating and cooling thermostat set point variability between ComStock models to reflect the thermostat set point variability between real buildings. For example, some offices could be expected to set their heating thermostat to 72°F, whereas others might set it to 70°F. The ComStock methodology allows this variation to exist in the models.

Building automation data from three industry-provided private data sources with over 3,700 buildings were used to derive the distributions of thermostat set points that are used to assign set points to the applicable ComStock models. Table “Building Counts With Thermostat Data by Building Type” shows the counts of buildings with thermostat data available in the data set by building type. The data set includes the time series heating and cooling set points that were used to determine the occupied heating and cooling set points for each building. In turn, these were used to create probability distributions of thermostat set points by building type when aggregating across the data set. For building types with less than 25 samples in the data set, the distribution for all building types was used, as smaller sample sizes cannot reliably be extrapolated to represent a population. The resulting heating and cooling probability distributions, per applicable building type, are shown in Figure “Heating thermostat set point (Fahrenheit) distributions per building type.” and Figure “Cooling thermostat set point (Fahrenheit) distributions per building type.”, respectively. Note that some outliers exist in the data set at very low prevalence, such as offices with heating set points of 61°F. These outliers are incorporated into ComStock models at a similar low prevalence to reflect the wide diversity of commercial buildings.

<div id="tab:bas_thermostat_count_by_btype" data-source="tables/thermostat_bas_count.tex">

| **Building Type**       | **Building Count** |
|:------------------------|:-------------------|
| Food Service/Restaurant | 1,817              |
| Mercantile Retail       | 1,692              |
| Food Sales/Grocery      | 164                |
| Office                  | 31                 |
| School                  | 16                 |
| Warehouse               | 4                  |
| Hotel                   | 4                  |
| Hospital                | 2                  |
| Outpatient              | 2                  |

Building Counts With Thermostat Data by Building Type

</div>

<figure id="fig:htg_therm_setpoints">
<img src="figures/heating_setpoints.png" style="width:100.0%" />
<figcaption>Heating thermostat set point (Fahrenheit) distributions per building type.</figcaption>
</figure>

<figure id="fig:clg_therm_setpoints">
<img src="figures/cooling_setpoints.png" style="width:100.0%" />
<figcaption>Cooling thermostat set point (Fahrenheit) distributions per building type.</figcaption>
</figure>

### Unoccupied Thermostat Setbacks

An unoccupied thermostat setback defines the difference in the temperature set point from the occupied thermostat set point, for either heating or cooling, which is used during periods where the building is unoccupied. For example, an office might have an occupied heating set point of 71°F, but an unoccupied thermostat setback of 6°F for when the building is unoccupied, resulting in an unoccupied thermostat set point of 65°F (71°F - 6°F). This setback would be expected to save HVAC energy by relaxing the temperature requirements when there are no occupants in the building. This section describes ComStock’s methodology for assigning unoccupied thermostat setback prevalence, as well as the setback temperature delta, for both heating and cooling.

The prevalence of thermostat setbacks in ComStock models is determined by building type using CBECS 2012. Each building type has some fraction of buildings with a thermostat setback, and some fraction without. The CBECS survey does not provide details on thermostat set point and setback temperatures, but it does provide survey responses as to whether heating and cooling setbacks are used, and whether these setbacks are manual. The survey responses are summarized by building type in Figure “Percentage of buildings with thermostat setbacks by building type from the CBECS 2012 survey.”. However, it seems likely that many respondents who claim to implement manual setbacks do not reliably do so; we made a conservative assumption that only 20% of manual setbacks would be counted as reliably practicing thermostat setbacks (manually adjusting the thermostat every night before leaving and every morning upon entering). The fraction of ComStock models that include thermostat setbacks is shown in Table “Fraction of ComStock Buildings With Thermostat Setbacks by Building Type”. Note that the timing of the thermostat setbacks coincides with the assigned hours of operation for a specific model, the methodology for which is described in Section “Hours of Operation and Occupancy”.

<div id="tab:thermostat_setback_prev" data-source="tables/thermostat_setback_prev.tex">

| **Building Type**      | **Fraction of Models With Thermostat Setback** |
|:-----------------------|:-----------------------------------------------|
| FullServiceRestaurant  | 0.57                                           |
| Grocery                | 0.63                                           |
| LargeOffice            | 0.77                                           |
| MediumOffice           | 0.76                                           |
| PrimarySchool          | 0.9                                            |
| QuickServiceRestaurant | 0.46                                           |
| RetailStandalone       | 0.63                                           |
| RetailStripmall        | 0.9                                            |
| SecondarySchool        | 0.95                                           |
| SmallOffice            | 0.77                                           |
| Warehouse              | 0.56                                           |

Fraction of ComStock Buildings With Thermostat Setbacks by Building Type

</div>

### Unoccupied Thermostat Setbacks Informed by Building Automation System Data

The method for determining the magnitude of the temperature setback for buildings with unoccupied temperature setbacks is described in this section. This methodology is used for the following building types: full service restaurant, large office, medium office, primary school, quick service restaurant, retail standalone, retail strip mall, secondary school, small office, and warehouse. In warehouse buildings, this methodology only applies to the office space type within the building.

The magnitudes of the temperature setbacks are determined using the same data sets and methods described in Section “Thermostat Set Points Informed by Building Automation System Data” for thermostat set points; probability distributions are created for each building type. The relationship between the thermostat set points and the delta setbacks is shown in Figure “Thermostat heating and cooling set point-setback delta correlation from BAS data sources; all building types.”. The resulting heating and cooling thermostat delta setback temperature probability distributions, for each applicable building type, are shown in Figure “Thermostat heating setback delta temperature probability distributions per building type.” and Figure “Thermostat cooling setback delta temperature probability distributions per building type.”, respectively.

<figure id="fig:therm_heating_setback">
<img src="figures/heating_setbacks.png" style="width:100.0%" />
<figcaption>Thermostat heating setback delta temperature probability distributions per building type.</figcaption>
</figure>

<figure id="fig:therm_cooling_setback">
<img src="figures/cooling_setbacks.png" style="width:100.0%" />
<figcaption>Thermostat cooling setback delta temperature probability distributions per building type.</figcaption>
</figure>

### Thermostat Setpoints Not Informed by Building Automation System Data

Hospitals, outpatient buildings, small hotels, and large hotels do not sample thermostat setpoints or setbacks from the BAS distributions. Their zones hold the stock setpoints and setbacks of their space types (Table “Stock thermostat setpoints and unoccupied setback deltas by space type ( F). These are the values a space type carries before any sampled setpoint or setback is applied; a setback delta of zero means the space type holds its setpoint around the clock and never receives a sampled setback. The source column names the building type whose prototype thermostat schedules the record was derived from.”). Patient rooms, operating rooms, emergency rooms, and hotel guest rooms hold one temperature around the clock; the office, corridor, lobby, restroom, and storage spaces in these buildings carry the office setpoints and setbacks of the stock data, and the exam, imaging, nurses station, and physical therapy spaces carry the outpatient clinic’s. A hospital’s building type definition sets every setback delta to zero, so no space in a hospital sets back.

#### Warehouses

Heating thermostat setpoints for warehouse storage spaces are adjusted from the prototype model defaults in order to better calibrate warehouse energy consumption to the CBECS truth data set, informed by CBECS 2018 (U.S. Energy Information Administration 2018a) responses to the “Percent Heated” and “Percent Cooled” questions as well as engineering judgement. The warehouse building type definition sets the heating setpoint of both the bulk and the fine storage space types to 61°F, in place of the stock values of 45°F and 60°F, and the storage space types hold it around the clock. Warehouses do not sample a heating setpoint, since a sampled setpoint would also replace the office’s; the office portion of the warehouse keeps the office space type’s stock heating setpoint (Table “Stock thermostat setpoints and unoccupied setback deltas by space type ( F). These are the values a space type carries before any sampled setpoint or setback is applied; a setback delta of zero means the space type holds its setpoint around the clock and never receives a sampled setback. The source column names the building type whose prototype thermostat schedules the record was derived from.”) and takes the sampled heating setback delta. No cooling setpoint is sampled for warehouses. Bulk storage is not cooled; its stock cooling setpoint is above the temperature at which a space counts as cooled. Fine storage holds a cooling setpoint of 85°F, and the office portion of warehouses follows the office space type’s stock cooling setpoint.

