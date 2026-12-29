<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_9_hvac.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_9_hvac.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_9_hvac.md | section: Outdoor Air Ventilation Rates | lines: 109-184 -->
## Outdoor Air Ventilation Rates

Commercial buildings require outdoor ventilation air when the building is occupied. The design outdoor air rate for a system is the minimum amount of outdoor air the system must supply while the building is occupied. The amount of outdoor air required for an HVAC system is calculated by the combined needs of the space type(s) served by a system.

ComStock design outdoor air ventilation rates are a property of the space type and the template family. Each space type names its ASHRAE Standard 62.1 ventilation category, and the ventilation data carries, for that category, a flow rate per person and a flow rate per area, and in some cases an air change rate. For buildings whose HVAC template is ASHRAE 90.1-2004 or later, or DEER 2007 or later, the rates are those of ASHRAE Standard 62.1: Ventilation for Acceptable Indoor Air Quality or DEER standard rates, with ASHRAE Standard 170 rates for the health care space types (patient rooms, exam rooms, operating rooms, emergency rooms, imaging, and recovery, which are ventilated by air changes per hour) and no outdoor air for unoccupied support spaces whose ventilation is provided by exhaust. For the DOE Ref and earlier DEER templates, the rates are those the reference building models of that era carried, which drew on ASHRAE Standard 62-1999 and are generally higher per person and lower per area. The rates for every space type are shown in Table “Design outdoor air rates by space type, as cfm per person / cfm per ft2. The 90.1 column applies to the ASHRAE 90.1-2004 and later and DEER 2007 and later templates; the DOE Ref column applies to the DOE Ref and earlier DEER templates, which carry the ventilation rates of the reference building models of their era. A space type with zero in both columns receives no outdoor air through its ventilation requirement.”. Combined, these components determine the design outdoor air requirement for each space and its respective HVAC system. The ASHRAE templates sum the per-person and per-area components; the DEER templates take the greater of the two, following the California calculation method. The design outdoor air of a model is therefore determined by its space type composition (Section “Space Type Ratios”) and its HVAC template.

How the design outdoor air is held during operation depends on the HVAC template. Under the ASHRAE 90.1 and DEER templates, multizone VAV systems hold the design minimum outdoor air volume at every supply flow, as an airflow measurement station or a reset damper does. Under the DOE Ref templates, the minimum outdoor air damper of a multizone VAV system is set to its design position at design supply flow and left there, the common control before outdoor airflow measurement and damper reset, so that outdoor air falls with the supply fan at part load. Health care facilities are the exception: a building with air-change ventilated rooms keeps the minimum outdoor air volume at every supply flow under every template, because hospital ventilation was designed and inspected to health facility guidelines that required outside air quantities to remain constant while the system is in operation.

Some ComStock HVAC system types are residential style systems (denoted “residential” in Table “Fuel Type Category for ComStock HVAC System Types”). These systems do not include ventilation air and are an exception to the aforementioned ASHRAE-62.1 outdoor air methodology. Although commercial buildings all require outdoor ventilation air per code, some commercial buildings in the stock use residential systems without outdoor air. This is reflected in ComStock through the use of these residential system types. ComStock’s HVAC system selection methodology is described further in Section “HVAC System Types Probability Distributions”.

<div id="tab:ventilation_rates" data-source="tables/ventilation_rates.tex">

| **Space Type** | **90.1 Templates (cfm/person / cfm/ft<sup>2</sup>)** | **DOE Ref Templates (cfm/person / cfm/ft<sup>2</sup>)** | **Source** |
|:---|:---|:---|:---|
| **Space Type** | **90.1 Templates** | **DOE Ref Templates** | **Source** |
| audience seating - gymnasium - secondary school | 7.5 / 0.06 | 20 / 0 | ASHRAE 62.1, Spectator areas |
| audience seating - secondary school | 5 / 0.06 | 15 / 0 | ASHRAE 62.1, Auditorium seating area |
| classroom/lecture/training | 10 / 0.12 | 16.95 / 0 | ASHRAE 62.1, Classrooms (age 9 plus) |
| classroom/lecture/training - primary school | 10 / 0.12 | 16.95 / 0 | ASHRAE 62.1, Classrooms (age 9 plus) |
| classroom/lecture/training - secondary school | 10 / 0.12 | 16.95 / 0 | ASHRAE 62.1, Classrooms (age 9 plus) |
| computer room | 5 / 0.06 | 5 / 0.06 | curated \| ASHRAE 62.1-2019 |
| conference/meeting/multipurpose | 5 / 0.06 | 20 / 0 | ASHRAE 62.1, Conference/meeting |
| corridor | 0 / 0.06 | 0 / 0.05 | ASHRAE 62.1, Corridors |
| corridor - hospital | 0 / 0.06 | 0 / 0.05 | ASHRAE 62.1, Corridors |
| corridor - primary school | 0 / 0.06 | 0 / 0.05 | ASHRAE 62.1, Corridors |
| corridor - secondary school | 0 / 0.06 | 0 / 0.05 | ASHRAE 62.1, Corridors |
| datacenter/high ite | 5 / 0.06 | 5 / 0.06 | curated \| ASHRAE 62.1-2019 |
| datacenter/low ite | 5 / 0.06 | 5 / 0.06 | curated \| ASHRAE 62.1-2019 |
| dining | 7.5 / 0.18 | 20 / 0 | ASHRAE 62.1, Restaurant dining rooms |
| dining - cafeteria/fast food | 7.5 / 0.18 | 20 / 0 | ASHRAE 62.1, Cafeteria/fast-food dining |
| dining - primary school | 7.5 / 0.18 | 20 / 0 | ASHRAE 62.1, Cafeteria/fast-food dining |
| dining - secondary school | 7.5 / 0.18 | 20 / 0 | ASHRAE 62.1, Cafeteria/fast-food dining |
| electrical/mechanical | 0 / 0.06 | 0 / 0.06 | curated \| ASHRAE 62.1-2019 |
| emergency room | 0 / 0 / 2 ACH | 0 / 0 / 2 ACH | curated \| ASHRAE 170-2021 |
| exam/treatment | 0 / 0 / 2 ACH | 0 / 0 / 2 ACH | curated \| ASHRAE 170-2021 |
| exercise area | 20 / 0.06 | 20 / 0 | ASHRAE 62.1, Health club/aerobics room |
| food preparation | 7.5 / 0.12 | 0 / 0.47 | ASHRAE 62.1, Kitchen (cooking) |
| food preparation - deli/bakery | 7.5 / 0.12 | 0 / 0.47 | ASHRAE 62.1, Kitchen (cooking) |
| food preparation - primary school | 7.5 / 0.12 | 0 / 0.47 | ASHRAE 62.1, Kitchen (cooking) |
| food preparation - secondary school | 7.5 / 0.12 | 0 / 0.47 | ASHRAE 62.1, Kitchen (cooking) |
| guest room | 5 / 0.06 | 15 / 0 | ASHRAE 62.1, Bedroom/living room |
| imaging | 0 / 0 / 2 ACH | 0 / 0 / 2 ACH | curated \| ASHRAE 170-2021 |
| laboratory | 10 / 0.18 | 0 / 1.4 | ASHRAE 62.1, Science laboratories |
| laundry/washing | 5 / 0.12 | 25 / 0 | ASHRAE 62.1, Laundry rooms, central |
| laundry/washing - coin-operated laundries | 7.5 / 0.12 | 25 / 0 | ASHRAE 62.1, Coin-operated laundries |
| library - primary school | 5 / 0.12 | 16.95 / 0 | ASHRAE 62.1, Libraries (public assembly) |
| library - secondary school | 5 / 0.12 | 16.95 / 0 | ASHRAE 62.1, Libraries (public assembly) |
| lobby | 5 / 0.06 | 15 / 0 | ASHRAE 62.1, Main entry lobbies |
| lobby - primary school | 5 / 0.06 | 15 / 0 | ASHRAE 62.1, Main entry lobbies |
| lobby - secondary school | 5 / 0.06 | 15 / 0 | ASHRAE 62.1, Main entry lobbies |
| locker room | 0 / 0.5 | 0 / 0.5 | curated \| ASHRAE 62.1-2019 |
| lounge/breakroom | 5 / 0.12 | 5 / 0.12 | curated \| ASHRAE 62.1-2019 |
| nurses station | 5 / 0.06 | 20 / 0 | ASHRAE 62.1, Reception areas |
| office | 5 / 0.06 | 20 / 0 | ASHRAE 62.1, Office space |
| operating room | 0 / 0 / 4 ACH | 0 / 0 / 4 ACH | curated \| ASHRAE 170-2021 |
| patient room | 0 / 0 / 2 ACH | 0 / 0 / 2 ACH | curated \| ASHRAE 170-2021 |
| physical therapy | 20 / 0.06 | 20 / 0.06 | curated \| ASHRAE 62.1-2019 |
| playing area - primary school | 20 / 0.18 | 20 / 0 | ASHRAE 62.1, Gym, sports arena (play area) |
| playing area - secondary school | 20 / 0.18 | 20 / 0 | ASHRAE 62.1, Gym, sports arena (play area) |
| recovery | 0 / 0 / 2 ACH | 0 / 0 / 2 ACH | curated \| ASHRAE 170-2021 |
| restroom | 0 / 0 | 0 / 0 | curated \| ASHRAE 62.1-2019 |
| restroom - primary school | 0 / 0 | 0 / 0 | curated \| ASHRAE 62.1-2019 |
| restroom - secondary school | 0 / 0 | 0 / 0 | curated \| ASHRAE 62.1-2019 |
| retail | 7.5 / 0.12 | 0 / 0.3 | ASHRAE 62.1, Sales (except as below) |
| retail - mass merchandising | 7.5 / 0.12 | 0 / 0.3 | ASHRAE 62.1, Sales (except as below) |
| retail - supermarket | 7.5 / 0.06 | 0 / 0.3 | ASHRAE 62.1, Supermarket |
| shaft | 0 / 0 | 0 / 0 | ASHRAE 62.1, None |
| stairwell | 0 / 0 | 0 / 0.05 | ASHRAE 62.1, None |
| storage | 0 / 0.12 | 0 / 0.12 | curated \| ASHRAE 62.1-2019 |
| storage - warehouse - medium to bulky palletized items | 10 / 0.06 | 1 / 0.05 | ASHRAE 62.1, Warehouses |
| storage - warehouse - smaller hand-carried items | 10 / 0.06 | 1 / 0.05 | ASHRAE 62.1, Warehouses |

Design outdoor air rates by space type, as cfm per person / cfm per ft<sup>2</sup>. The 90.1 column applies to the ASHRAE 90.1-2004 and later and DEER 2007 and later templates; the DOE Ref column applies to the DOE Ref and earlier DEER templates, which carry the ventilation rates of the reference building models of their era. A space type with zero in both columns receives no outdoor air through its ventilation requirement.

</div>

