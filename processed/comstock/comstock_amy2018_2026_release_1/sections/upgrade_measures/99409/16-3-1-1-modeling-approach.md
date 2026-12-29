<!-- comstock comstock_amy2018_2026_release_1 | upgrade_measures | measure_pdfs/99409.pdf | status: osti_pdf | source_url: https://docs.nlr.gov/docs/fy27osti/99409.pdf | publication_url: https://docs.nlr.gov/docs/fy27osti/99409.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: upgrade_measures/measure_pdfs/99409.md | section: 3.1.1  Modeling Approach | lines: 296-310 -->
## 3.1.1  Modeling Approach

This study leverages the PVWatts ®  EnergyPlus ®  objects. PVWatts is a National Laboratory of the Rockies (NLR) tool that estimates the energy production of PV systems [7]. The workflow takes the baseline ComStock energy models and applies PVWatts objects with total power levels corresponding to 40% of each model's roof area , multiplied by a 21% panel efficiency. The panels are fixed with no tracking. This workflow is repeated for all ComStock models. The individual performance assumptions for the PV modules are summarized in Table 4 and described further in the individual upgrade documentation.

Table 4. Assumptions for PV Modeling

| Parameter                | Value            |
|--------------------------|------------------|
| Inverter Efficiency      | 96%              |
| DC/AC Ratio              | 1.10             |
| System Losses            | 14%              |
| Panel Related Efficiency | 21%              |
| Panel Area               | 40% of roof area |
| Title and Azimuth        | Varies           |

