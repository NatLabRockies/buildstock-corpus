<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/3_sampling.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/3_sampling.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/3_sampling.md | section: Stock Estimation | lines: 6-369 -->
## Stock Estimation

Any estimate of the energy consumption of the U.S. commercial building stock relies heavily on an estimate of how much floor area of each type of building exists in each part of the country. As shown by CBECS (U.S. Energy Information Administration 2018) and others, energy consumption of commercial buildings predominantly scales with floor area, not with building count. An accurate estimate of building floor area is therefore a critical input into any stock modeling tool focused on energy or energy-related metrics.

A secondary issue is the type of building associated with each floor area. Although accurately estimating the total floor area of commercial buildings is necessary, it is not sufficient, as building type also has an impact on energy use intensity (EUI), measured in units of energy use per square foot per year. As an example, a large office with a data center would be expected to have a dramatically higher electric load per square foot than an unconditioned warehouse.

The goal of the stock estimation process is to identify the type, floor area, and location of buildings across the United States. This task is complicated by a number of factors, including data sources that are inconsistent across the United States. However, floor area estimation is central to ensuring that ComStock is accurate for its intended use cases. ComStock takes a three step approach towards achieving an accurate estimate. To begin, national data sources are assembled to present overlapping (and often conflicting) reports of the U.S. commercial building stock. Second, the buildings reported by the various data sources are assigned a consistent set of type descriptors—e.g., large office or secondary school. Finally, the various data sets are amalgamated to create a final, consistent data set that is used in the sampling process.

### Data Sources

ComStock’s stock estimation is assembled using several data sources. The primary data sources are CoStar, a commercial building real estate intelligence broker, Homeland Infrastructure Foundation-Level Data (HIFLD), a Department of Homeland Security database that provides cross-agency information on critical infrastructure assets across the United States, and LightBox, a parcel and assessor data set that supplies the spatial and physical-characteristics backbone of the blend, including footprint geometry, square footage, number of stories, year built, and land area. Hospitals come from a fourth source, the American Hospital Association (AHA) Annual Survey (American Hospital Association 2022). These data sets, due to their business-/mission-driven use cases, tend to have very high accuracy for the buildings they represent. However, the major downside of these data sources, at the time of purchase and processing, is that the buildings they do not collect data on are not represented in any manner. While this is challenging, it is easier to adjust/correct for this sparsity than to use other data sets in which buildings are incorrectly and inconsistently represented.

CoStar is a “leading provider of commercial real estate data and marketplace listing platforms. Its data offerings contain in-depth analytical information on over five million commercial real estate properties related to various subsections, including office, retail, multifamily, healthcare, industrial, self-storage, and data centers” (CoStar 2020). CoStar’s data is driven by commercial leases and commercial sales data, and is updated with millions of dollars’ worth of research per year. CoStar’s data set is not always complete, both in terms of geography and building type. For example, building types that are rarely bought and sold, such as schools and major hospital complexes, are less likely to be represented in CoStar’s database.

HIFLD is a set of data tables assembled by the U.S. Department of Homeland Security to support critical infrastructure awareness, disaster recovery, and various other uses. Their databases include information on critical infrastructure facilities such as refineries and military bases, but also include information on schools (which are often used as disaster assistance centers) and hospitals. This is particularly useful, as these are two of the key building types that are less likely to be represented in CoStar. The schools data set provided by HIFLD always provides information on the number of students enrolled in a given school, which is used as a proxy to determine the floor area of the school when not otherwise available. Stock estimates before 2026 R1 also took hospitals from HIFLD. Its hospital table fails to report the number of beds in a given hospital (which was likewise used to scale floor area) in approximately half the states in the United States, and in these cases data from states that do report this information were generalized and used to infer the floor area in states without data. Beginning with the 2026 R1 stock estimate, hospitals come from the AHA Annual Survey instead.

The AHA Annual Survey (American Hospital Association 2022) reports the number of beds and the gross floor area of each hospital, so hospital floor area no longer has to be inferred from beds, and its coverage is more consistent across the country than that of the HIFLD hospital table. The 2022 survey is corrected in two steps before it is used. First, the floor area that many hospitals report includes space that does not belong to the hospital itself, most notably freestanding outpatient centers and offices. Hospitals are sorted into six categories, using the number of beds as the primary indicator and floor area as a secondary indicator (Centers for Medicare & Medicaid Services 2026; Definitive Healthcare 2025): critical access hospitals (1-25 beds), small community hospitals (26-100 beds), community general acute hospitals (101-250 beds), regional referral hospitals (251-500 beds), academic medical centers (501-1,000 beds), and quaternary academic medical centers (more than 1,000 beds). In every category, two-sample Kolmogorov–Smirnov tests show that hospitals that report a freestanding outpatient center have a different distribution of floor area per bed than hospitals that do not, with more floor area per bed. The floor area per bed of each hospital with an outpatient center is rescaled to match the distribution of the hospitals without one, and the removed area is assigned to a separate outpatient building group rather than to the hospital. Second, some hospitals still report a floor area per bed that is not realistic for their size. These are screened with an adjusted boxplot (Hubert and Vandervieren 2008), which sets the fences of each category from the medcouple, a robust measure of skewness, as shown in Equation eqn:adjusted_boxplot.
``` math
\begin{align}
\label{eqn:adjusted_boxplot}
\text{fences} =
\begin{cases}
  \left[Q_{1} - 1.5\, e^{-4\,MC}\, IQR,\; Q_{3} + 1.5\, e^{3\,MC}\, IQR\right] & \text{if } MC \geq 0 \\
  \left[Q_{1} - 1.5\, e^{-3\,MC}\, IQR,\; Q_{3} + 1.5\, e^{4\,MC}\, IQR\right] & \text{if } MC < 0
\end{cases}
\end{align}
```
where:

- **Q<sub>1</sub>** and **Q<sub>3</sub>** are the first and third quartiles of floor area per bed in the category

- **IQR** is the interquartile range, Q<sub>3</sub> $`-`$ Q<sub>1</sub>

- **MC** is the medcouple of floor area per bed in the category

The fences give a realistic range of floor area per bed for each category. The categories are used only for these corrections; ComStock represents every hospital with its single hospital building type. Each hospital in the 2026 R1 stock estimate carries its own census tract. That estimate holds 5,952 hospitals with 2.10 billion ft$`^2`$ of floor area in all 50 states and the District of Columbia; the 2025 R3 estimate, built from HIFLD, held 3,224 hospitals with 0.84 billion ft$`^2`$ in 48 states. As for every building type, ComStock’s national hospital floor area is then matched to CBECS, as described next.

LightBox is a commercial provider of nationwide parcel and assessor data that connect to buildings, addresses, and zoning. Whereas CoStar and HIFLD determine which buildings enter the stock and are keyed to transaction activity and critical-infrastructure missions, LightBox supplies the spatial characteristics: footprint geometry, square footage, number of stories, year built, and land area. This parcel-level foundation is valuable because it is not conditioned on a building being bought, sold, or designated as critical infrastructure, so it provides consistent physical descriptors across the full range of commercial building types, including those sparsely represented in the transaction- and mission-driven sources.

Although these data sets provide excellent coverage of buildings they consider, they do not provide full and complete coverage of commercial buildings across the United States. Of particular note, using these data sources results in an estimate of U.S. commercial buildings that differs from that published by CBECS. The ComStock team, after significant discussion, has decided to treat the CBECS estimate of the floor area of each building type as a truth data set. Following the sampling of the CoStar, HIFLD, LightBox, and AHA data sets, the CBECS estimates are used to “true up” the numbers on a national basis. As a result, ComStock’s floor area estimates match CBECS’ by building type on a national basis. Although other truth data sources were considered, CBECS’ centrality to all commercial energy use estimation made it the obvious and consistent choice for estimating the U.S. commercial building stock’s energy use.

### Building Type Assignments

Building type definitions frequently do not match across data sources. This is particularly noticeable in the case of CoStar, CBECS, and DOE prototype buildings data sources. The DOE prototype building models, discussed further in Section “Building Type”, defines specific combinations of space types as “building types,” which are then used by ComStock. The building types represented by the DOE prototype building models were decided on during the development of their precursors, the DOE reference building models (Deru et al. 2011). As such, “translating” building types across data sources introduces a layer of complexity.

ComStock maps the building type definitions from each data source to a specific building type from the DOE prototype buildings to maximize consistency. While these mappings are imperfect, they represent the best efforts of the ComStock team to capture the unique energy-related characteristics of different building types within the modeling framework created and used by DOE over the last 15 years. Table “Building Type Mapping Across Data Sources” shows the mapping from the CoStar building types, the HIFLD tables, and the AHA Annual Survey to the DOE prototype buildings, and from the DOE prototype buildings to CBECS’ Principal Building Activity Plus.

<div id="tab:building_types" data-source="tables/building_type_cross_datasets.tex">

<table>
<caption>Building Type Mapping Across Data Sources</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>CoStar Building Type</strong></th>
<th style="text-align: left;"><strong>HIFLD Table or AHA</strong></th>
<th style="text-align: left;"><strong>DOE Prototype and ComStock Building Type</strong></th>
<th style="text-align: left;"><strong>CBECS Principle Building Activity Plus</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Retail: Bar</td>
<td rowspan="2" style="text-align: left;">Not applicable</td>
<td rowspan="2" style="text-align: left;">Full service restaurant</td>
<td style="text-align: left;">Restaurant/cafeteria</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Restaurant</td>
<td style="text-align: left;">Bar/pub/lounge</td>
</tr>
<tr>
<td style="text-align: left;">Not applicable</td>
<td style="text-align: left;">AHA Annual Survey</td>
<td style="text-align: left;">Hospital</td>
<td style="text-align: left;">Hospital/inpatient health</td>
</tr>
<tr>
<td style="text-align: left;">Hospitality: Hotel</td>
<td rowspan="12" style="text-align: left;">Not applicable</td>
<td rowspan="2" style="text-align: left;">Large hotel</td>
<td rowspan="2" style="text-align: left;">Hotel</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Hospitality: Hotel casino</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Office: Industrial live/work unit</td>
<td rowspan="6" style="text-align: left;">Office</td>
<td style="text-align: left;">Administrative/professional office</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Office: Office live/work unit</td>
<td style="text-align: left;">Bank/other financial</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Office: Office/residential</td>
<td style="text-align: left;">Government office</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Bank</td>
<td style="text-align: left;">Medical office (non-diagnostic)</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Flex</td>
<td rowspan="2" style="text-align: left;">Other office</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Office: Service</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Health care: Rehabilitation center</td>
<td rowspan="4" style="text-align: left;">Outpatient</td>
<td rowspan="2" style="text-align: left;">Medical office (diagnostic)</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Health care: Skilled nursing facility</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Office: Medical</td>
<td rowspan="2" style="text-align: left;">Clinic/other outpatient health</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Health care</td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;">Not applicable</td>
<td style="text-align: left;">Education: Public schools</td>
<td rowspan="2" style="text-align: left;">Primary/secondary school</td>
<td style="text-align: left;">Elementary/middle school</td>
</tr>
<tr>
<td style="text-align: left;">Education: Private schools</td>
<td style="text-align: left;">High school</td>
</tr>
<tr>
<td style="text-align: left;">Retail: Fast food</td>
<td rowspan="25" style="text-align: left;">Not applicable</td>
<td rowspan="2" style="text-align: left;">Quick service restaurant</td>
<td rowspan="2" style="text-align: left;">Fast food</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> General retail: Fast rood</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Department store</td>
<td rowspan="4" style="text-align: left;">Retail</td>
<td rowspan="2" style="text-align: left;">Retail store</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Freestanding</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Garden center</td>
<td rowspan="2" style="text-align: left;">Other retail</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> General retail: Freestanding</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Hospitality: Motel</td>
<td rowspan="2" style="text-align: left;">Small hotel</td>
<td rowspan="2" style="text-align: left;">Motel or inn</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Hospitality</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Flex: Showroom</td>
<td rowspan="7" style="text-align: left;">Strip mall</td>
<td rowspan="7" style="text-align: left;">Strip shopping mall</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Storefront</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Storefront retail/office</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail: Storefront retail/residential</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Specialty: Post office</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Retail</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> General retail</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Flex: Light distribution</td>
<td rowspan="9" style="text-align: left;">Warehouse</td>
<td rowspan="3" style="text-align: left;">Distribution/shipping center</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Flex: Light manufacturing</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Industrial: Distribution</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Industrial: Service</td>
<td rowspan="3" style="text-align: left;">Nonrefrigerated warehouse</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Industrial: Showroom</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Industrial: Truck terminal</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Industrial: Warehouse</td>
<td rowspan="3" style="text-align: left;">Self-storage</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Specialty: Airplane hangar</td>
</tr>
<tr>
<td style="text-align: left;"><span>1-1</span> Specialty: Self-storage</td>
</tr>
<tr>
<td style="text-align: left;">Retail: Supermarket</td>
<td style="text-align: left;">Grocery</td>
<td style="text-align: left;">Grocery store</td>
</tr>
</tbody>
</table>

</div>

It is important to note that only one of the CoStar, HIFLD, LightBox, and AHA data sets is used to represent each type of DOE prototype building—that is, no building type is pulled from more than one data set. This ensures that any errors that exist in any one data set are independently corrected by the CBECS normalization. According to CBECS’ estimation, the amalgamation of the CoStar, HIFLD, LightBox, and AHA data sets accounts for 63% of the energy use and 63% of the floor area of commercial buildings in the United States. The remaining 37% of energy use not represented is due to several CBECS building types that are not included in ComStock yet such as mixed-use office and religious worship. Figure “CBECS Principal Buildings Activity Plus building types not covered by ComStock on an energy use basis.” shows the building types not represented in the ComStock model, on a CBECS Principal Building Activity Plus basis, and their relative contribution to the commercial building energy use in the United States. As can be seen in the figure, mixed-use offices represent the largest un-modeled building classification by energy use, followed by recreation, other, religious worship, nursing home/assisted living, and social/meeting buildings. Although these building types all consume energy, the ComStock team does not have sufficient information to make a reasonable estimate of their energy use, either annually or on a time-series basis, using the approach discussed in Section “Space Type Ratios”.

<figure id="fig:types_not_represented">
<img src="figures/cbecs_2018_comstock_coverage.png" />
<figcaption>CBECS Principal Buildings Activity Plus building types not covered by ComStock on an energy use basis.</figcaption>
</figure>

DOE prototype building type is used to represent a significant amount of the U.S. building stock but is also not used in many cases due to concerns regarding its accurate representation of specific building sub-types. The following list discusses each building type, and what buildings it does and does not represent, as understood by ComStock’s developers.

- **Full Service Restaurant**: Both sit-down restaurants and bars are included in this category, as both typically require significant cooking and sanitation equipment for their operation.

- **Grocery Store**: Grocery stores, also commonly referred to as supermarkets, are buildings whose primary purpose is the sale of food and dry goods rather than general merchandise. This category includes facilities that feature extensive refrigerated and frozen storage, fresh produce, and prepared foods, typically supported by substantial lighting, heating, ventilation, and refrigeration equipment loads. Convenience stores, small specialty food shops, and general merchandise retailers that include grocery sections are not represented by this category.

- **Hospital**: Hospitals are taken from the AHA Annual Survey (Section “Data Sources”). Their floor area is that of the hospital itself: floor area that a hospital reports for freestanding outpatient centers is removed. Outpatient clinics and other non-hospital medical buildings are represented by the Outpatient building type.

- **Large Hotel**: Large hotels are differentiated from small hotels on the basis of conference or casino spaces. Hotels that have major facilities for conferences, events, or gambling are classified as large hotels.

- **Offices**: Offices are divided up into three subsets: small, medium, and large. Each type of office is based on the thresholds used by American Society of Heating, Refrigerating and Air-Conditioning Engineers (ASHRAE) Appendix G (ASHRAE 2010), which include both size and number of stories. In the case of large offices, there are additional probability distributions that determine what percent (if any) of the office is a data center.

- **Outpatient**: Outpatient facilities, as represented in ComStock, include non-hospital medical centers, rehabilitation centers, and medical offices.

- **Primary School**: The primary school type is used to represent all schools that do not include secondary or post-secondary education, i.e., grades 9 and beyond. Schools that provide education for pre-secondary to post-secondary students (e.g., grades 5-12) are classified as secondary schools. This grouping means that any daycare facilities classified as schools by HIFLD are included as primary schools, unless the facilities also support secondary students.

- **Quick Service Restaurant**: Quick service restaurants consist entirely of fast food restaurants.

- **Retail**: This category predominantly features large national retailers, excluding grocery stores. This includes big box stores, garden centers, department stores, and any other freestanding retailers that do not include a significant grocery section.

- **Secondary School**: Secondary schools incorporate all schools that offer instruction to pupils in grades 9-12. No post-secondary institutions (e.g., community colleges and universities) are represented by ComStock unless they fall into another building type defined herein.

- **Small Hotel**: Small hotels encompass all hotels that do not have significant spaces for conferences, meetings, or gambling.

- **Strip Mall**: Strip malls encompass all multi-tenant retail buildings, as well as single-tenant buildings that are not classified as large retailers, such as post offices, showrooms, etc. These buildings have additional probability distributions that determine how much of the building floor area (if any) is a restaurant. This is critically important, as restaurants have a far higher EUI and as a result can cause strip malls to have far higher energy uses than would otherwise be expected in a stand alone retail building.

- **Warehouse**: Warehouses are perhaps the most differentiated building type in the commercial building stock. They are represented in ComStock as a conjunction of office spaces and high-bay spaces. This building type is used to model distribution centers, light manufacturing, and some showroom and truck terminal spaces, as well as airplane hangars, service depots, and self-storage centers. The spaces encompass a large number of functions; however, it is difficult to differentiate these spaces when examining national databases of building stock characteristics. This makes further disambiguation of these buildings impossible without additional data sources.

### Data Amalgamation for Sampling

The stock estimation process draws on the four data sets, described above (CoStar, HIFLD, LightBox, and AHA), each of which describes an overlapping, and often conflicting, portion of the U.S. commercial building stock. Before these data sets can be sampled, they must be reconciled into a single, internally consistent inventory. The goal of the data amalgamation step is to produce a unified, anonymized, county-level characterization of the building stock by blending these source data sets into one record set from which sampling occurs. Records are not joined by address or by a shared identifier, because such keys are unreliable across independently maintained data sets. Instead, records are matched by the spatial overlap of their building footprints, and each candidate match is then accepted or rejected using a weighted distance score computed over building characteristics. The result is a per-county file that constitutes the building inventory data set from which ComStock samples are drawn (see Section 3.4, Sampling Methodology, for how samples are subsequently generated).

#### Data Retention and Dissemination

The source data sets are licensed, and their retention and redistribution are therefore subject to the terms of the agreements under which they were obtained. As a result, the blended output is anonymized and aggregated to the county level. The published inventory characterizes the building stock without exposing any of the underlying licensed records. Raw data is deleted once its permitted use is complete.

#### Geographic Keys and Vintages

Census geographic codes (FIPS) identify a location by its state, county, tract, and block or block group. These pieces are padded with leading zeros and combined into a single GISJOIN identifier that acts as a shared location reference across data sets. The source data contains two Census vintages (2010-based and 2020-based keys), and each identifier’s construction is checked for correct length so that keys of the wrong vintage or format are flagged rather than mismatched. When a record cannot be scored into a one-to-one match, these geographic keys also serve as the fallback grouping level, as described in the handling of unresolved records below.

#### Unique Building Identifiers

The spatial matching at the core of the amalgamation relies on the Unique Building Identifier (UBID). The UBID was developed by Pacific Northwest National Laboratory (PNNL) under DOE’s Building Technologies Office as an open, geospatially grounded way to identify building records, building on the Google Plus Codes open-location standard (Wang et al. 2019). It exists to overcome the shortcomings of traditional matching keys. Street addresses are brittle, prone to formatting and spelling variation, and have no geospatial basis; they also break down for buildings with multiple addresses (e.g., row homes) or with no address at all (e.g., campus buildings). Matching on a single representative latitude/longitude point is likewise fragile, since independently sourced points for the same building rarely coincide.

A UBID instead encodes the north-axis-aligned bounding box of a building’s footprint as a centroid plus four cardinal extents (see Figure “UBID generation process applied to example building footprint in New York City wang_ubid_2019”). Its key advantage for blending is that two independently constructed UBIDs can be compared with high confidence to determine whether they reference the same building. UBIDs also obey *containment*, so a building can be tested for membership within a campus, and identifiers scale naturally down to parts of buildings and up to groups of them. This makes spatial overlap, rather than string or point matching, the basis for cross-data set joins.

<figure id="fig:ubid">
<img src="figures/ubid_generation.png" />
<figcaption>UBID generation process applied to example building footprint in New York City <span class="citation" data-cites="wang_ubid_2019">(Wang et al. 2019)</span></figcaption>
</figure>

***Constructing UBIDs from tabular data.*** When a data set lists buildings as rows in a table instead of drawn shapes, UBIDs are built from three pieces of information: latitude, longitude, and an estimated footprint size in square feet. From the footprint, we work out how far to extend the box around the building’s center point in each direction. That distance is then converted into small latitude and longitude offsets using a simplified version of the Haversine formula that treats latitude as fixed, which keeps the conversion straightforward while remaining accurate enough at the scale of a single building.

Each box is intentionally made larger than the building’s estimated footprint. This padding accounts for the fact that real buildings aren’t perfect squares and that coordinates are rarely exact. Making the boxes bigger means we catch more potential matches, at the cost of some precision. The amount of padding varies by source: 1.5 for land-area boxes, 2 for point sources, and 3 for footprint boxes.

***Footprint estimation feeding the geometry.*** Where a footprint is not given directly, it is derived: total square footage divided by the number of stories, with a minimum size enforced for tall buildings, and footprints for point sources inferred from stand-in measures like capacity. Because footprint size determines how big the UBID box is, these estimates directly affect which buildings overlap, and therefore which pairs are considered as possible matches.

***Producing candidate pairs.*** Candidate matches are generated by identifying boxes that overlap, using PNNL’s *buildingid crossref* command-line tool. This step is intentionally generous: it casts a wide net to gather possible pairs, and the distance scoring described below does the actual work of accepting or rejecting each one.

#### Distance Metrics and Scoring

Spatial overlap alone is insufficient to confirm a match, because nearby or overlapping boxes may belong to different buildings. Each candidate pair is therefore scored on how similar the two records are across a set of physical attributes, and the pair is rejected if the records are too dissimilar. This scoring is the core of the amalgamation method.

For commercial matches, the composite distance $`d`$ is the sum of four normalized component distances: year built, square footage, number of stories, and building type:
``` math
\begin{equation}
  d = d_{yb} + d_{sf} + d_{ns} + d_{\mathrm{type}}
  \label{eq:composite-distance}
\end{equation}
```

Each component is scaled to a comparable range so that no single attribute dominates the score:

- **Year-built distance**: the absolute difference in year built, divided by an approximately 20-year normalizer, with missing values imputed to a mid-range penalty and the result capped at 1.
  ``` math
  \begin{equation}
      d_{yb} = \min\!\left(1,\ \frac{\lvert yb_{c} - yb_{l} \rvert}{20}\right)
      \label{eq:d-yb}
  \end{equation}
  ```

- **Square-footage distance**: the absolute difference in area divided by a scaled sum of the two areas. Both areas feed into the denominator, and the score therefore reflects how far apart they are in proportional terms rather than by raw square footage (e.g., a 500-square-foot gap matters more between two small buildings than between two large ones).
  ``` math
  \begin{equation}
      d_{sf} = \frac{\lvert sf_{c} - sf_{l} \rvert}{(sf_{c} + sf_{l})/3}
      \label{eq:d-sf}
  \end{equation}
  ```

- **Stories distance**: the difference in number of stories divided by a roughly 10-story normalizer, then square-rooted so that large gaps are compressed rather than counted at full weight. Missing values are given a mid-range penalty.
  ``` math
  \begin{equation}
      d_{ns} = \sqrt{\frac{\lvert ns_{c} - ns_{l} \rvert}{10}}
      \label{eq:d-ns}
  \end{equation}
  ```

- **Type distance**: a lookup into a type-distance table that assigns a numeric penalty for pairing one data set’s building type with another’s more general type. This is a way of translating two different classification systems onto a single shared scale so they can be compared directly.

***Acceptance thresholds (“validation limits”).*** A candidate pair is accepted only if its composite distance $`d`$ is below the validation limit of 2.2. The limit is an explicit, tunable parameter and differs by matcher tier (see Section “Match Resolution Cascade” below). The type-distance values carry a hard limit in the overall matcher; pairs whose building types are too dissimilar are excluded outright, no matter how well their other attributes line up.

***Domain-specific validators.*** Beyond the combined distance score, point-source matches run additional sanity checks (e.g., a minimum ratio of floor area to occupant capacity) that reject pairings that are geographically plausible but don’t make physical sense. These act as standalone veto conditions rather than as another factor folded into the distance score.

#### Match Resolution Cascade

Matching proceeds in ordered tiers. Each tier works only with the records left unresolved by the prior tier, so that higher-confidence scoring rules get first claim on the data:

- **Tier 1—primary footprint match.** Footprint-UBID candidates are scored by the distance measure $`d`$, and the lowest-$`d`$ partner is selected for each record under the strictest validation limit.

- **Tier 2—secondary (land-area) match.** Records still unmatched are retried using the larger land-area geometry rather than footprint geometry. This catches buildings set back from the street, whose footprints did not overlap. The same scoring is applied to the wider shape.

- **Tier 3—aggregate match.** This tier handles the case of one large building in the parcel data corresponding to several smaller records in the commercial data (e.g., a single warehouse that the commercial data set lists as multiple tenants). The smaller records are grouped and matched to the single large record if their combined floor area is close enough to the large record’s area. Because the small records are combined rather than matched one-to-one, building types are allowed to differ more than in earlier tiers. Once matched, the large record’s floor area is divided among the smaller records in proportion to their sizes.

Within a tier, candidates are prioritized by size and assigned one at a time, so that each record is claimed only once. This prevents the same floor area from being double counted.

#### Handling Unresolved Records

Records that never clear a validation limit are not discarded. Instead, they are aggregated by generalized building type and location. Each aggregate keeps the sum, minimum, maximum, mean, and median of each feature, along with a count of how many records had actual (non-empty) values. This preserves the building stock these records represent without forcing a false one-to-one match. That way, unmatched floor area still contributes to the county-level inventory even where individual records could not be paired.

#### County-Level Quality Control

Several integrity checks protect the blended output before and after scoring. First, a population-density sanity check compares total parcel floor area per person against a defined cutoff and can drop an entire county’s parcel contribution when the result is implausible. Second, removing duplicate UBIDs and verifying that geographic keys are the expected length further protect the integrity of the inventory throughout the process.

#### Output: The Building Inventory Data Set

The per-county outputs together form a building inventory data set; a characterization of the building stock by type, size, vintage, number of stories, and location. As a final step, the inventory is converted from individual building data points into probability distributions across geographic areas, and the stock is therefore represented by the statistical likelihood of each building characteristic within a region rather than as discrete, individually matched records. This distribution-based data set is the population from which ComStock models are sampled (see Section “Sampling Methodology” for more detail).

