<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/bric_rate_impact_calculator.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/bric_rate_impact_calculator.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/bric_rate_impact_calculator.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/bric_rate_impact_calculator.md | section: BuildStock Rate Impact Calculator | lines: 2-14 -->
# BuildStock Rate Impact Calculator

# How-to: Calculate Custom Rates with the BuildStock Rate Impact Calculator

The BuildStock Rate Impact Calculator (BRIC) estimates how utility rate structures and building efficiency upgrades interact to affect customer energy bills across a region. It combines NLR's ResStock (residential) and ComStock (commercial) building stock datasets with PySAM's utility rate engine to bill thousands of simulated buildings under real or custom tariffs, before and after an upgrade, and optionally under several alternative rate designs at once.

The calculator can help answer questions such as:
-	**How would a new time-of-use rate change bills for commercial buildings in my county?**
-	**Does a heat pump upgrade still save customers money under our utility's current tariff?**
-	**Which building types would pay more, and which would pay less, under an alternative rate design?**

This guide covers the workflow, explains how sampling **weights** work in each dataset (essential for reading the numbers correctly), and walks through every section of the Results page with guidance on interpretation.

