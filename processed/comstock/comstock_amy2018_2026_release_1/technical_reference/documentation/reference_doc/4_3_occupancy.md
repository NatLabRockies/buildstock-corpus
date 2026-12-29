<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_3_occupancy.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_3_occupancy.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# Hours of Operation and Occupancy

## Hours of Operation

### Overview

Hours of operation are added to the model using operation start time and duration inputs. The start times and durations are assigned to each model through the sampling process using a set of distributions based on building type. They are then further broken down by weekday and weekend (Figure “Operating hours' start time distributions.” and Figure “Operating hours' duration distributions.”). When applied to the model, the start time and duration establish the building’s operating start and end times for weekdays and for weekends. Every schedule in the model is parametric (Section “Occupancy Schedules”): a schedule is authored as a set of control points placed relative to the operating start and end times, so the sampled hours are not applied by stretching or shifting a fixed profile but by expanding each schedule around the building’s own start and end times. Occupancy, lighting, plug loads, hot water draws, thermostat setbacks, and HVAC availability are all built from the same start and end times, which keeps them coordinated. Note that because the weekday and weekend start times and durations are sampled independently, they are not aligned in a given building model.

Some space uses keep their own clock regardless of the building’s operating hours. A hotel guest room is occupied overnight when the front desk is quiet, and a hospital’s nurses stations, patient rooms, emergency rooms, exam rooms, and kitchen operate around the clock. The schedule sets for these space types are flagged to ignore the building hours of operation and expand at their authored timing. Space types flagged as critical operation (data centers, operating rooms, patient rooms, emergency rooms, nurses stations, recovery rooms) additionally run their zone HVAC equipment continuously and count as always occupied for the purpose of air loop operation schedules.

### Hours of Operation Derivation

We derived the hours of operation by applying the method introduced in (Bianchi et al. 2020) to 1 year of AMI data from 6,070 buildings spread across eight utilities (the commercial schedules AMI data set). We first extracted the two-dimensional distribution of *High Load Start Time* and *High Load Duration* from this AMI data set, as an approximation of the schedule of hours of operations for each building type. Then, we compared this distribution with the inputs of ComStock at the start of the [End-Use Load Profiles](https://www.nrel.gov/buildings/end-use-load-profiles.html) (EULP) calibration.

Figure “Number of samples by building type and utility in the commercial AMI data set used to derive hours of operation schedules. See EULP Final Technical Report Table 10 for more detail. For example, "epb" is AMI data from Chattanooga, TN.” lists the number of buildings for each building type from each utility’s AMI data set that was considered during the EULP project. The utility data sets and names are listed in Table 10 of the EULP Final Technical Report (Wilson et al. 2022). Among the 15 building types considered in ComStock, 14 can be found in the commercial schedules AMI data set. The only exception is secondary schools, because all schools were grouped together in the AMI data.

We compared the distribution extracted from the commercial schedules AMI data set with the inputs of ComStock at the start of the EULP calibration. The results of the small office building type are presented in Figure “Distribution of small office hours of operations extracted from AMI data (from seven utilities), by day type and season, and compared to ComStock before updates. This figure shows how the hours of operation (start time and duration of the high load period) are influenced by season (all utilities are combined in this plot).” to illustrate the process, because this building type has the largest sample size in the AMI data set. We considered two day types, working day vs. non-working day, and two season definitions—one defined by month, and the other defined by daily average outdoor air temperature. The distribution of hours of operation is more diffuse in the AMI data set than in the ComStock inputs at the start of EULP calibration. Also, the duration of high load is smaller in the real AMI data than in the previous ComStock assumptions.

We explored whether and how the hours of operation are influenced by season (in Figure “Distribution of small office hours of operations extracted from AMI data (from seven utilities), by day type and season, and compared to ComStock before updates. This figure shows how the hours of operation (start time and duration of the high load period) are influenced by season (all utilities are combined in this plot).”) and by utility (in Figure “Distribution of small office hours of operations extracted from AMI data (from seven utilities), by utility and day type, and compared to ComStock before updates. This figure shows how the hours of operation (start time and duration of the high load period) are influenced by utility region (all seasons are combined in this plot).”). Some differences can be observed; however, due to the modeling complexity and the desire to create a nationally applicable approach that avoids overfitting to a specific utility region, we combined the AMI data across seasons and utilities to generate a distribution of hours of operation for each building type. These new distributions were applied to ComStock in place of the existing distributions.

## Occupancy

### Occupancy Density

Occupants are assigned to individual space types as an occupancy density (people/1000 ft<sup>2</sup>). This value, when multiplied by the total zone floor area, determines the maximum number of people in a zone. Table “Occupant density (people per 1,000 ft2) by space type. The 90.1 column applies to the ASHRAE 90.1-2004 and later and DEER 2007 and later templates; the DOE Ref column applies to the DOE Ref and earlier DEER templates. Building-type overrides from the ComStock building type definitions are noted where they apply.” shows the occupancy densities for all space types included in ComStock.

Occupant density is a property of the space type and the template family, looked up through the space type’s ASHRAE 62.1 ventilation category. For buildings whose templates are ASHRAE 90.1-2004 and later or DEER 2007 and later, the densities are the default occupant densities tabulated in ASHRAE Standard 62.1 for each ventilation category (ASHRAE 2004); where the standard tabulates no density for a category, the density of the corresponding prototype space type is used, and the data records which source applies. For the DOE Ref and earlier DEER templates, the densities are those of the reference building models of that era, which drew on ASHRAE Standard 62-1999 and the International Building Code 2003 (International Code Council 2003). The building type definitions override a density only where a building type uses a space differently from the stock-wide record; the one such override in the current definitions is the hospital cafeteria, which is held at 10 people per 1,000 ft<sup>2</sup> rather than the fast-food dining density of its ventilation category. Hotel guest rooms carry the ASHRAE 62.1 bedroom density of 10 people per 1,000 ft<sup>2</sup>; the fraction of rooms that are occupied on a given night is represented through the guest room occupancy schedule rather than through separate occupied and vacant room space types.

### Occupancy Schedules

The maximum number of people in a zone (calculated from occupancy density and zone floor area) is multiplied by a fractional occupancy schedule with values ranging from zero to one to capture the variation in building occupancy throughout the day. Each space type carries a parametric schedule set that binds five schedules: occupancy, interior lighting, electric equipment, gas equipment, and hot water equipment. The occupancy schedule is the primary schedule of the set, and the four load schedules are derived from it, as described in Section “Interior Lighting Schedules”.

An occupancy schedule is authored as a short list of control points rather than as a fixed hourly profile. Each control point is a time, stated relative to the operating start time (*st*) or end time (*et*)—*st-1*, *st*, *et-1*, *et+6*—and a value, stated as the schedule’s base fraction, its peak fraction, or a fraction of the range between them. A separate list of control points is authored for weekdays, Saturdays, and Sundays and holidays, and for the summer and winter design days. Each schedule also carries standalone start and end times, which are used when the building supplies no hours of operation. When the model is built, the building’s sampled weekday and weekend start and end times replace the standalone times, and the control points are expanded to a 15-minute profile by smooth interpolation between consecutive points, held flat from midnight to the first point and from the last point to midnight. Figure “Expansion of a parametric schedule from four control points placed relative to the operating start time (st) and end time (et). The sampled hours of operation set st and et; the control points are then interpolated to a 15-minute profile and held flat outside the first and last points.” illustrates the expansion of a four-point profile. A space type whose set is flagged to keep its own clock expands at its authored times instead.

The control points were fitted to source schedules rather than authored from scratch, and each schedule set records the provenance of its occupancy profile. Most profiles were fitted to the occupancy schedules in the Pacific Northwest National Laboratory building energy standards support data, which underlie the ASHRAE 90.1 prototype buildings, or to the occupancy schedules of the ComStock prototype space types that preceded them, several of which were themselves derived from end-use data during the EULP project. A smaller number are the legacy prototype profiles carried over directly, and a few—hotel guest rooms and dwelling units, whose occupancy is highest overnight—were authored by hand. Figures “Weekday occupancy profiles of office, retail, education, and food service space types, expanded at each schedule's standalone start and end times. In a model, the building's sampled hours of operation replace the standalone times.” and “Weekday occupancy profiles of lodging, healthcare, warehouse, and support space types, expanded at each schedule's standalone start and end times. Guest rooms and the hospital patient care space types keep their authored timing regardless of the building's hours of operation.” show the weekday occupancy profiles of the space types that make up most of the stock’s floor area, expanded at each schedule’s standalone hours. Table “Parametric schedule sets by space type. Occupancy lists the standalone start and end hour, the base and peak fractions, the number of control points, and the provenance of the fitted profile. Each load column lists the derivation type, the base and peak fractions, and the response parameter (r) where the derivation uses one.” lists the schedule set of every space type with its standalone hours, base and peak fractions, number of control points, and provenance.

Occupancy schedules in ComStock buildings are further adjusted so that the total daily occupancy in the building stock does not exceed the average daily occupancy of the United States building stock as derived from analysis of locations in the American Time Use Survey (U.S. Bureau of Labor Statistics (BLS) 2018) Activity file. This adjustment applies a 23% reduction factor to all occupant schedule values, resulting in a peak daily total occupancy in ComStock models of approximately 115M people.

### Occupancy Activity Schedules

Occupancy activity schedules represent the total heat gain per person, including convective, radiant, and latent heat. An internal EnergyPlus algorithm determines the fraction of the total load that is sensible and latent. The sensible portion is further divided into radiant and convective using the default fraction radiant value. ComStock uses a constant activity level of 120 watts per person in every space type, in every state.

<figure id="fig:start_time">
<img src="figures/start_time.png" style="width:100.0%" />
<figcaption>Operating hours’ start time distributions.</figcaption>
</figure>

<figure id="fig:duration">
<img src="figures/duration.png" style="width:100.0%" />
<figcaption>Operating hours’ duration distributions.</figcaption>
</figure>

<figure id="fig:parametric_control_points">
<img src="figures/parametric_control_points.png" style="width:90.0%" />
<figcaption>Expansion of a parametric schedule from four control points placed relative to the operating start time (st) and end time (et). The sampled hours of operation set st and et; the control points are then interpolated to a 15-minute profile and held flat outside the first and last points.</figcaption>
</figure>

<figure id="fig:parametric_occupancy_1">
<img src="figures/parametric_occupancy_1.png" style="width:100.0%" />
<figcaption>Weekday occupancy profiles of office, retail, education, and food service space types, expanded at each schedule’s standalone start and end times. In a model, the building’s sampled hours of operation replace the standalone times.</figcaption>
</figure>

<figure id="fig:parametric_occupancy_2">
<img src="figures/parametric_occupancy_2.png" style="width:100.0%" />
<figcaption>Weekday occupancy profiles of lodging, healthcare, warehouse, and support space types, expanded at each schedule’s standalone start and end times. Guest rooms and the hospital patient care space types keep their authored timing regardless of the building’s hours of operation.</figcaption>
</figure>

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-ashrae_62.1_2004" class="csl-entry">

ASHRAE. 2004. *Ventilation for Acceptable Indoor Air Quality*. <a href="https://ashrae.iwrapper.com/ASHRAE_PREVIEW_ONLY_STANDARDS/STD_62.1_2019" class="uri">Https://ashrae.iwrapper.com/ASHRAE_PREVIEW_ONLY_STANDARDS/STD_62.1_2019</a>.

</div>

<div id="ref-bianchi2020modeling" class="csl-entry">

Bianchi, Carlo, Liang Zhang, David Goldwasser, Andrew Parker, and Henry Horsey. 2020. “Modeling Occupancy-Driven Building Loads for Large and Diversified Building Stocks Through the Use of Parametric Schedules.” *Applied Energy* 276: 115470.

</div>

<div id="ref-icc_2003" class="csl-entry">

International Code Council. 2003. *2003 International Building Code*. <a href="https://codes.iccsafe.org/content/IBC2018?site_type=public" class="uri">Https://codes.iccsafe.org/content/IBC2018?site_type=public</a>.

</div>

<div id="ref-atus2018" class="csl-entry">

U.S. Bureau of Labor Statistics (BLS). 2018. *American Time Use Survey (ATUS), 2018*. Https://www.bls.gov/tus/.

</div>

<div id="ref-eulp_final_report" class="csl-entry">

Wilson, Eric J. H., Andrew Parker, Anthony Fontanini, et al. 2022. *End-Use Load Profiles for the u.s. Building Stock: Methodology and Results of Model Calibration, Validation, and Uncertainty Quantification*. National Renewable Energy Laboratory. <https://doi.org/10.2172/1854582>.

</div>

</div>
