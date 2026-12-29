<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/3_sampling.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/3_sampling.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/3_sampling.md | section: Sampling Methodology | lines: 475-623 -->
## Sampling Methodology

### Overview

ComStock’s new segment allocation sampling methodology uses a two-step process to create the national dataset. This new approach improves upon previous methods by enhancing accuracy, particularly for rural and less densely populated areas, while also reducing computational costs. This section provides a detailed description of the processes involved in generating sampled models from defined sample segments and allocating the sampled models using the previously described stock data.

The first step in the segment allocation sampling process is creating a set of representative models, referred to as "sampled models." These models are selected using a combination of expert judgment and data-driven techniques to ensure they represent the diversity and variability of U.S. commercial buildings covered by ComStock. The sampled models capture a wide range of characteristics, such as building type, size, vintage, and energy system configurations. This step ensures that all major aspects of the covered U.S. commercial building stock are available in the dataset across geographic regions.

In the second step, the "stock truth data" estimate, which provides estimates of the types, sizes, and vintages of buildings by location, is used to allocate the sampled models to specific geographic regions. The stock truth data estimates what buildings of what type, size, and vintage are located where, based on the results of Section “Data Amalgamation for Sampling”. This allocation is performed quasirandomly to match each sampled model to areas where it is most relevant. The result is a statistical representation of the entire commercial building stock across the United States.

This two-step process is a significant change to the prior ComStock sampling process, with significant benefits in accurate representation of small or rural areas. In addition, this approach significantly decreases the computational expense of creating ComStock datasets, helping offset the increasing size of ComStock datasets across releases. However, the method introduces challenges for projects that require highly resolved weather data alignment with external sources, such as those involving nodal demand and renewable energy resource modeling. Please refer to the Implications section for discussion of the implications of the sampling approach used.

### Method

#### Step 1: Generation of Sampled Model Specification

ComStock’s commercial building energy models, discussed in detail in Section “The Building Specification”, are specified through a collection of input arguments; for example, building type, energy code of heating, ventilating, and air conditioning (HVAC) equipment, weekend start time, location, and economizer fault status. These are five examples of ~100 input arguments used in ComStock’s building energy modeling workflow. The full factorial combination of each supported input of every attribute is dozens of orders of magnitude too large to feasibly model. Therefore, a smaller subset of possible combinations of inputs must be selected for use in ComStock.

Some ComStock inputs, such as building type or size, are obvious and significant drivers of the energy consumption of a building. While an input such as weekend start time is impactful in the weekend load shape of the building, this input is far less impactful than if the building is 10,000 vs 100,000 square feet (ft$`^2`$). Likewise, ComStock models not only the building stock as it exists today (the baseline), but also the impacts of different potential technical equipment or system upgrades and/or retrofits on the building stock. The upgrades are often highly reliant on the HVAC system already in place in the building, as many options for retrofitting buildings are highly dependent on the manner of and equipment associated with space conditioning equipment distribution throughout a building. Likewise, the building energy code is a significant driver of the energy efficiency of all building components and depends on the American Society of Heating, Refrigerating and Air-Conditioning Engineers (ASHRAE) climate zone. These considerations formed the basis for selecting segmentation variables. These variables define the new sample space for generating the sampled models.

The five variables selected as segmentation variables serve as fixed boundaries for ComStock results. Any combination of segmentation variables not modeled in the sampled models will not be represented in the published dataset, and every building in the truth dataset with a specific combination of segmentation variables is represented only by sampled models with matching segmentation variables. After significant consideration, we selected the following inputs as segmentation variables for the purpose of creating sampled models, in no particular order:

- **Building type.** The building type in ComStock specifies the proportion of various spaces within the building and all associated loads. In addition, it is the primary dependency for many distributions defining the operational schedule of a building. In practice, when a user filters ComStock results by geography, the building type is often the first variable used to segment (i.e., group) the results for further analysis.

- **Heating fuel type.** The heating fuel type is important, particularly in colder climates, for accurately representing the use of secondary energy sources. For instance, in a region without widespread access to a natural gas distribution system, heating will have to be supplied either through electricity or delivered fuel such as fuel oil. This variable is fairly responsive to location; for example, New England has significantly increased rates of fuel oil as the heating fuel than the rest of the country.

- **HVAC system type.** As discussed earlier, the location and capacity of equipment, piping, and ducting is all largely dependent on the HVAC system type predominantly associated with a building. While two different HVAC systems may have roughly similar efficiencies in providing ventilation and space conditioning, the availability of existing duct, piping, and equipment infrastructure largely constrains the potential retrofits for that building. For instance, a large hotel that uses packaged terminal air conditioners (PTACs) for guest rooms likely does not have the physical space required to retrofit with a variable air volume (VAV) system, making any potential upgrade to a VAV system infeasible. The complexity of applicability logic for HVAC-related upgrade measures is significant and frequently a variable used in analyses of ComStock data results.

- **Building size bin.** Commercial buildings in the United States range from under 200 ft$`^2`$ (in the case of a roadside coffee shop) to over 5 million ft$`^2`$. In the United States, most of the energy used in commercial buildings between 1,000 and 1 million ft$`^2`$. However, analysis of CBECS data demonstrates that the HVAC system type is strongly tied to the square footage of the building. While the distribution of HVAC system types for buildings of 10,000 and 25,000 ft$`^2`$ may not be significantly different, the same cannot be said of buildings of 10,000 and 200,000 ft$`^2`$. In many building types, the impacts of these differences are significant. Put differently, although buildings of twice or half the size may have comparable attribute distributions, buildings with two orders of magnitude square footage difference often do not. To address this issue, the ComStock team created square footage bins that group together building square footages with generally consistent HVAC system types as reported via interpretation of CBECS data. These bins are documented in the building type size bin distribution.

- **Sampling region.** Sampling regions are collections of counties grouped together to serve ComStock’s need for a geographic segmentation variable. A building’s efficiency assumptions in ComStock are determined by using the combination of ASHRAE 90.1 code in force at the time of building construction and climate zone. While these assumptions are implemented through OpenStudio Standards and not directly in ComStock’s sampling, there is a 1:1 relationship between the ComStock-sampled value and the energy modeling implementation. For example, a state with a history of rapid statewide 90.1 code adoption will have a very different distribution of building efficiencies (and in some cases even equipment such as economizers) than states with no code requirements. Likewise, buildings in colder climates require significantly increased insulation in comparison to buildings in, say, San Diego. ComStock currently implements code requirements on a state basis using data collected through the Building Code Assistance Project (BCAP) and ASHRAE 169-2006 climate zone definitions. For more information, refer to Section “Location” and Section “Energy Code”. To account for the combination of building codes and climate zones, we grouped counties across the United States together by using their state code adoption history and climate zone. We grouped counties with seven or fewer cumulative incremental code cycle adoption differences (as reported by BCAP) together, as well as counties with the same ASHRAE 169.1-2006 climate zones. Incremental code cycle adoption differences measure the number of code differences between states for each BCAP reporting cycle (i.e., 90.1 2007 and 90.1 2004 would have a difference of 1, whereas 90.1 2004 and 90.1 2013 would have a difference of 4). In California, we only grouped California Energy Commission (CEC) climate zones with sufficiently similar heating degree days/cooling degree days distributions and low numbers of buildings together, specifically 1 and 2, 4 and 5, 6 and 7, 11 and 12, and 14 and 15. Table tbl:cec_climate_zone_to_sampling_region shows the mapping of CEC climate zone to ComStock sampling region. Finally, we made manual adjustments to remove any resulting regions with a low count of commercial buildings by joining them with their most equivalent regions covering significant numbers of commercial buildings. The resulting 62 sampling regions are shown in Figure “Map of sampling regions used by ComStock.”. Note that the only noncontinuous regions are the cyan region across Kansas and Missouri, the fuchsia region in New York State, the yellow region in New Hampshire and Rhode Island, the deep green region in New Jersey and Pennsylvania, the royal blue region in West Virginia, the tan region in Michigan and Wisconsin, and the teal region in Colorado. Alaska and Hawaii, not shown, are each a single sampling region.

<figure id="fig:sampling_regions">
<img src="figures/sampling_regions.png" style="width:100.0%" />
<figcaption>Map of sampling regions used by ComStock.</figcaption>
</figure>

Figure “Diagram of segment selection based on segmentation variables, such as sampling region, building type, size bin, fuel type, and HVAC system type.” shows the segment selection process based on segmentation variables. We selected combinations of the segmentation variables to be included in the sampled models and grouped the stock truth data by the segmentation variables. In addition, we summed and ordered the square footage associated with each combination. We then calculated the cumulative percent square footage covered by the combinations, and selected the combinations contributing to 99% of total square footage preferentially by square footage represented. Finally, if any combinations of building type, heating fuel type, building size bin, and sampling region (i.e., all segmentation variables except HVAC system type) are not included in the selected segments, then the combination is added back into the selected segments with the highest square footage HVAC system type for that collection of segmentation variables. This process ensures that most buildings in the stock truth data estimate are represented and ensures that uncommon fuel types or building types in a region are still represented, albeit with less HVAC system type diversity.

<figure id="fig:sampling_bucket_definition_process">
<img src="figures/sampling_bucket_definition_process.png" style="width:100.0%" />
<figcaption>Diagram of segment selection based on segmentation variables, such as sampling region, building type, size bin, fuel type, and HVAC system type.</figcaption>
</figure>

The set of selected segments in the standard dataset release 2024 Release 2 is 12,835. Each of these buckets is allotted 12 samples. Each of these 12 samples is randomly sampled using the network of tsv files representing the balance of ComStock building characteristic distributions described in Table “Building Characteristic Distributions Included in the ComStock Sampling Process, Including Probabilistic Dependencies and Descriptions”, with the five segmentation variables associated with the specific segment held constant. In this way, there are precisely 12 modeled samples per selected segment, with the exception that there are some model failures during simulation that result in one or two of the models not being included within a selected segment. Simultaneously, the distributions of nonsegmentation variables are adequately represented across the modeled samples. We used a pseudorandom sampling methodology when sampling the nonsegmentation variables.

The result of this process is the complete modeled samples set (154,020 models) commonly referred to as the "buildstock.csv" (the filename historically associated with this file). The process by which the variables in this file are converted into energy models and simulated is discussed in Section “The Building Specification”. The simulation results of this file are then inputted into the next step of the sampling process.

#### Step 2: Allocation of Sampled Models

The modeled sample set obtained from the first step contains well over an order of magnitude fewer building energy models than there are actual buildings in the United States covered by ComStock (154,000 vs 6 million). Section “Building Type Assignments” details which building types in the commercial building stock ComStock currently covers. To best represent the covered commercial building stock, each of the buildings in the stock truth data needs to be assigned one (or more) building energy model results from the modeled sample set. This process, the allocation of sampled models to the stock truth data, takes place in postprocessing, following the generation of the building energy models and calculation of their annual and time series results.

The allocation process begins by importing the stock truth data estimate. Each row of this dataset is a representative building in the United States based on the estimation and analysis process discussed earlier in this document. Although each of these buildings has an estimated square footage, building type, year of construction, and number of stories, many other key aspects of the building such as HVAC system are difficult to estimate without high-fidelity data. As a result, the allocation process attempts to more properly represent the uncertainty in these unknown variables through allocating multiple results from the modeled sample set. This data science technique, referred to as bootstrapping , helps ensure that when examining areas with fewer buildings, the uncertainty of both baseline energy use and upgrade savings is more accurately represented. ComStock currently uses a bootstrapping value of 3. Each of the rows in the stock truth data is duplicated three times and assigned an initial weight of 0.33, indicating that each row represents one-third of a real building believed to exist per the stock truth estimate.

Although initial weights have been assigned, directly allocating the modeled sample set to the stock truth data is not yet possible. This inability is because the segmentation-based approach used to generate the modeled sample set does not create a number of HVAC system type or fuel type models proportionate to the HVAC system type or fuel type probability distributions. Instead, we selected the key combinations of the primary variables as segments and assigned a number of samples. This approach results in a substantially improved representation of the variability of buildings within most segments but does not reproduce the HVAC system type or fuel type probabilities at the modeled sample set level. Therefore, to enable direct allocation from the modeled samples set to the truth data, both fuel type and HVAC system type must be sampled onto the bootstrapped truth data so that these distributions are accurately represented in the allocated dataset.

Three additions to the stock truth data are required prior to the allocation step:

- Introduce a new size bin variable which bins the square footage of each building by building type to align with the size bin primary variable used in the segment definition.

- Sample fuel type distributions, which depend on county and building type, first onto the bootstrapped stock truth data. Because each row already specifies a location at the census-tract level and a building type sampling, this distribution is easy.

- Sample the HVAC system type onto the updated bootstrapped stock truth data (as it depends on building type, census division, and fuel type), resulting in a bootstrapped stock truth data file that enables direct mapping to segments as defined in the modeled sample set.

Now that the primary variables used to define segments in the modeled sample set results align with the variables in the bootstrapped stock truth data, building energy modeling results from the modeled sample set can be allocated directly onto the bootstrapped truth data. This process is done iteratively for each segment. For each row in the segment’s bootstrapped stock truth data, a model from the matching modeled sample segment is drawn at random with replacement. Given that the square footage of the modeled sample and stock truth data will likely not match, the weight of that row in the stock truth data will be adjusted to correct (e.g., if a 5,000-ft$`^2`$-modeled sample was selected for a row with an estimated true square footage of 10,000 ft$`^2`$, the weight for that row would be doubled, from 0.33 to 0.66. This process results in the weighted square footage per building in the stock truth dataset perfectly matching the initial stock truth data.

For rows in the bootstrapped stock truth data that do not have a matching modeled sample segment (due to a very low probability combination of primary variables), the HVAC system type constraint is released for segment allocation and the row is then sampled at random from all modeled sample segments with equivalent sampling region, building type, size bin, and fuel type. This process results in slight deviations in the HVAC system type distributions, but only for system types with low probability for a specific fuel in a given census division.

Now that the modeled sample set has been allocated to the bootstrapped stock truth data, we applied the final CBECS normalization. The total weighted allocated square footage is divided by the total reported CBECS square footage by building type. The resulting factor is multiplied with the weights for each row by building type in the allocated bootstrapped stock truth data, ensuring that ComStock’s national stock-level square footage by building type matches what is reported in CBECS 2018.

At this point, the weighted allocated bootstrapped stock truth data is persisted. This file, referred to in code as the foreign key table or "fkt," can be aggregated and/or filtered to whatever geography is of interest and the associated modeled sample set IDs and weights used to calculate the ComStock representation for that geography. Currently, the results are aggregated and reported at the census Public Use Microdata Area, county, state, and national level.

### Implications of Sampling Approach for Users

The segment allocation sampling process described earlier has several benefits. However, there are important limitations and one notable regression to consider from the previous implementation regarding weather representation. The benefits will be described first, followed by the limitations, and finally the regression.

#### Benefits

The segment allocation sampling approach achieves a significant increase in the representation of covered commercial buildings in areas where said buildings are relatively uncommon or not dense (e.g., rural or sparsely populated areas). In the previous approach, multiple building types in rural areas would often not get randomly sampled and therefore not be modeled in ComStock, even though they were known to exist in the sampling space. Now, if these buildings are included in the stock truth data, they are represented in the ComStock results. This improved representation also applies to segments with relatively low counts, such as large office buildings. This improvement takes a significant step forward in addressing issues regarding low sample counts.

The next benefit is highly explicit mapping of ComStock results to the census-tract level. Although, as previously discussed in Section “Data Amalgamation for Sampling”, the stock truth data are estimates, the ComStock results at a census-tract level now represent the best-available information in the public ComStock dataset. This information enables cities and other geospatial entities that are defined as aggregations of census tracts to be more accurately assessed with the segment allocation sampling approach. Additionally, the new methodology allows for more streamlined and reliable analyses for sparsely populated counties. Historically, the ability of ComStock to represent these counties required significant additional work for the user, generally requiring manual joining of an assessor’s database and ComStock results from additional geographic regions.

A key additional change (which may be considered a benefit or limitation depending on viewpoint) is the bootstrapping approach used in the allocation step, particularly as it applies to upgrade calculations. Previously, a single sampled building energy model in a county might account for 10 similar archetypical buildings. In this case, if that building was randomly sampled with a PTAC HVAC system, then very few if any HVAC upgrade measures would be applicable for this building. Although this is reasonable if that single sample is one of 20 that are being analyzed, in aggregate this was often not the case. In the case of lower count building type and size combinations, we frequently observed the limitations of this approach. Now, instead of a single sample being allocated to each building, three samples are allocated (with replacement, as discussed previously). This change better reflects that ComStock cannot be certain which HVAC system type a building has (or for example when the lighting was last upgraded). As such, the upgrade savings estimates at a low sample count more accurately build in the propensity of ComStock’s TSV structure to upgrade analyses. Although this ability can increase the complexity of interpreting results on a line-by-line basis, it can also significantly increase the likelihood of ComStock estimates in a smaller sample count to accurately reflect our best knowledge.

#### Limitations

Although the improvements discussed earlier are significant, there is an ever-increasing risk of ComStock’s results being interpreted as more accurate than we believe them to be. The aggressive allocation to our stock truth estimate brings significant benefits, but the data lack information on many aspects of commercial buildings that determine their energy usage or saving potential to individual measures. While bootstrapping and a preference for aggregate result representations aim to address this limitation, ComStock cannot know the type of lights in a given building , the performance of key HVAC equipment, or the schedules of different equipment within the building, among many other factors. Despite the increased geographic granularity, our understanding of many key energy characteristics of buildings remains largely unchanged from the previous sampling methodology. We encourage interpreting the results as such. Increased granularity of what buildings of what type and size are where should not be interpreted to variables beyond that list.

#### Regressions

A key regression from the previous sampling approach is that the allocation process will select sampled models from within appropriate segments (including sampling region) for assignment without consideration for weather. This means that a building modeled using 2018 weather from Houston may be used throughout the Gulf Coast, within the bounds set by the sampling region. Sampling regions help to ensure that the ASHRAE 169.1 2006 climate zone is the same in almost all cases within a sampling region and state code adoption is likewise generally similar. This sampling approach, however, is a significant change from the previous one. The key negative implications of this change are that local coincident peaks across the stock within a small geography will have unaligned weather files, which may result in incorrect assessments of coincident peak time and magnitude. Likewise, upgrade analyses that are highly sensitive to coincident peak reduction may suffer, although the implications here are more uncertain at this time. The principal use case we identified that is significantly negatively impacted by this is grid-aligned modeling efforts at subnodal or subfeeder/circuit levels. As a result , the ComStock portfolio is working to provide alternate paths forward for this use case and will publish and validate methodologies on the [ComStock documentation website](https://nrel.github.io/ComStock.github.io/).

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-aha_annual_survey_2022" class="csl-entry">

American Hospital Association. 2022. *AHA Annual Survey*. Data set, Health Forum LLC.

</div>

<div id="ref-ashrae_901_2010" class="csl-entry">

ASHRAE. 2010. *Standard 90.1-2010 (i-p Edition) Energy Standard for Buildings Except Low-Rise Residential Buildings*. ASHRAE.

</div>

<div id="ref-cms_critical_access_hospitals" class="csl-entry">

Centers for Medicare & Medicaid Services. 2026. *Critical Access Hospitals*. <a href="https://www.cms.gov/medicare/health-safety-standards/certification-compliance/critical-access-hospitals" class="uri">Https://www.cms.gov/medicare/health-safety-standards/certification-compliance/critical-access-hospitals</a>.

</div>

<div id="ref-costar_10k" class="csl-entry">

CoStar. 2020. *Annual Report on Form 10-k*. <a href="https://s22.q4cdn.com/578731016/files/doc_financials/2020/ar/2020-Annual-Report-on-Form-10-K.pdf" class="uri">Https://s22.q4cdn.com/578731016/files/doc_financials/2020/ar/2020-Annual-Report-on-Form-10-K.pdf</a>.

</div>

<div id="ref-definitive_hospital_square_footage" class="csl-entry">

Definitive Healthcare. 2025. *Average U.S. Hospital Square Footage*. <a href="https://www.definitivehc.com/resources/healthcare-insights/average-us-hospital-square-footage" class="uri">Https://www.definitivehc.com/resources/healthcare-insights/average-us-hospital-square-footage</a>.

</div>

<div id="ref-doe_reference_buildings" class="csl-entry">

Deru, M, K Field, D Studer, et al. 2011. *U.s. Department of Energy Commercial Reference Building Models of the National Building Stock*. National Renewable Energy Laboratory. <https://doi.org/10.2172/1009264>.

</div>

<div id="ref-hubert2008adjusted" class="csl-entry">

Hubert, M., and E. Vandervieren. 2008. “An Adjusted Boxplot for Skewed Distributions.” *Computational Statistics & Data Analysis* 52 (12): 5186-201. <https://doi.org/10.1016/j.csda.2007.11.008>.

</div>

<div id="ref-eia2018cbecs" class="csl-entry">

U.S. Energy Information Administration. 2018. *2018 Commercial Building Energy Consumption Survey (CBECS)*. Https://www.eia.gov/consumption/commercial/data/2018/.

</div>

<div id="ref-wang_ubid_2019" class="csl-entry">

Wang, Na, Alex Vlachokostas, Mark Borkum, Harry Bergmann, and Sarah Zaleski. 2019. “<span class="nocase">Unique Building Identifier: A natural key for building data matching and its energy applications</span>.” *Energy and Buildings* 184 (February): 230-41. <https://doi.org/10.1016/j.enbuild.2018.11.052>.

</div>

</div>
