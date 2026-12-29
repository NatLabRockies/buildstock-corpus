<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/bric_rate_impact_calculator.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/bric_rate_impact_calculator.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/bric_rate_impact_calculator.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/bric_rate_impact_calculator.md | section: Units cheat sheet | lines: 203-229 -->
## Units cheat sheet

Electricity result columns carry an `electricity_` prefix to distinguish them from the fuel bill columns (`natural_gas_bill`, `propane_bill`, `fuel_oil_bill`). Results saved by older app versions used unprefixed names (`annual_bill`, `monthly_bills`, and so on) and are renamed automatically when the project is loaded.

| Quantity | ResStock | ComStock |
|---|---|---|
| `weight` column | Same scalar on every row (dwelling units per model) | Per row; one `bldg_id` may repeat across counties |
| `electricity_annual_bill`, `electricity_annual_energy_kwh`, `electricity_peak_demand_kw` (per row) | Per building (one household) | **Weighted** stock totals for that row |
| Per-building bill lens | `electricity_annual_bill` ($/household) | `cost_per_sqft` = bill ÷ (weight × ft²) |
| Mean / median statistics | $ per household (unweighted across models) | $/ft² (per-building intensity) |
| `total_annual_bill` | Σ weight × bill | Σ bill (already weighted) |
| Stock size metric | `units` = Σ weight (dwelling units) | `total_sqft` = Σ weight × ft² |
| Peak demand reporting | kW per dwelling | W/ft² |
| Savings in "Average" view | $ per household | $/ft² |
| Savings in "Total" view | Σ weight × savings | Σ savings (already weighted) |

Other result columns worth knowing:
- `scenario`: the scenario label.
- `rate_name` and `is_primary`: identify the rate sweep variant.
- `applicable`: whether the upgrade applies to this building.
- `rate_eligible`: whether the building is inside the rate's kW/kWh window.
- `bill_savings_pct`: savings as a fraction of the building's own baseline bill.
- `electricity_monthly_bills`: 12 monthly electricity values as a JSON list.
- `electricity_annual_fixed/energy/demand/min_charge`: the four charge components.
- `error`: non-null when PySAM failed for the row. These rows are excluded from statistics.
- Any `in.*` characteristic columns joined for filtering and segmenting.

