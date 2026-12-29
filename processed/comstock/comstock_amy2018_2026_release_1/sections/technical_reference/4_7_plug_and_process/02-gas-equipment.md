<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_7_plug_and_process.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_7_plug_and_process.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_7_plug_and_process.md | section: Gas Equipment | lines: 14-41 -->
## Gas Equipment

Gas equipment refers to any natural gas-powered interior equipment that is not used for space heating or water heating. Similar to electric equipment, there are many different types of gas equipment, so ComStock does not model each technology individually, but rather uses a gas intensity in BTU per hour per square foot, keyed on the space type in the same way as electric equipment. Gas kitchen equipment makes up the majority of the gas equipment modeled in ComStock. Kitchen equipment is discussed separately in Section “Kitchen Equipment”; the kitchen values in the data are placeholders that the kitchen equipment measure replaces with counted appliances. Outside kitchens, only the laundry and operating room space types carry gas equipment. The values used are shown in Table “Gas equipment power density (Btu/hr-ft2) by space type. Kitchen (food preparation) values are the placeholder loads that the kitchen equipment measure replaces with counted appliances, as described in Section sec:kitchen_equipment.”.

<div id="tab:gas_equip" data-source="tables/gas_equip.tex">

| **Space Type** | **Building Type** | **Btu/hr-ft<sup>2</sup>** | **Radiant** | **Latent** | **Lost** |
|:---|:---|---:|---:|---:|---:|
| food preparation | FullServiceRestaurant | 205.8 | 0.2 | 0.1 | 0.7 |
|  | Hospital | 51.2 | 0.5 | 0 | 0 |
|  | LargeHotel | 767 | 0.2 | 0.1 | 0.7 |
|  | QuickServiceRestaurant | 250.9 | 0.2 | 0.1 | 0.7 |
|  | SuperMarket | 8.5 | 0.2 | 0.1 | 0.7 |
| food preparation - deli/bakery | any | 100 | 0.2 | 0.1 | 0.7 |
| food preparation - primary school | any | 453.7 | 0.2 | 0.1 | 0.7 |
| food preparation - secondary school | any | 532.1 | 0.2 | 0.1 | 0.7 |
| laundry/washing | LargeHotel | 170 | 0.5 | 0 | 0 |
|  | SmallHotel | 129.9 | 0.2 | 0 | 0 |
| laundry/washing - coin-operated laundries | LargeHotel | 170 | 0.5 | 0 | 0 |
|  | SmallHotel | 129.9 | 0.2 | 0 | 0 |
| operating room | any | 23.9 | 0 | 0 | 0.5 |

Gas equipment power density (Btu/hr-ft<sup>2</sup>) by space type. Kitchen (food preparation) values are the placeholder loads that the kitchen equipment measure replaces with counted appliances, as described in Section “Kitchen Equipment”.

</div>

Gas laundry equipment, in the laundry space types of large and small hotels, represents gas clothes dryers, which are common in commercial drying applications. In operating rooms, in hospitals and outpatient buildings, a small amount of gas equipment represents steam sterilizers or autoclaves, which are used for sterilization during surgical procedures.

