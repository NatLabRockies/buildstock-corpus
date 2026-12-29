<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/bric_rate_impact_calculator.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/bric_rate_impact_calculator.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/bric_rate_impact_calculator.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/bric_rate_impact_calculator.md | section: Understanding weights | lines: 89-132 -->
## Understanding weights

Both datasets are *samples*: each building model represents a slice of the real stock, and the `weight` column is the number of real-world buildings (or dwelling units) that model stands for. The two datasets handle weights differently, and the app's math follows suit. Getting this right is the difference between reading a number as "a typical customer's bill" and "the whole region's bill."

### ResStock: one scalar weight, per-building bills

ResStock samples the residential stock at a fixed rate, so **every row carries the same weight**: a single dwelling-units-per-model value fixed by the release. The app reads this scalar once from the metadata.

- **Bills are computed per building.** Each model's unscaled 8,760-hour load goes through PySAM, so `annual_bill` is what *one household* of that type would pay. Tier boundaries, demand charges, and fixed charges apply at true household scale.
- **Weights enter only at aggregation:**
  - Totals: `total_annual_bill = Σ (weight × annual_bill)`, in dollars across the represented stock.
  - `units = Σ weight`, the dwelling units represented.
  - Means and medians are simple per-model statistics (each model counts once), representing the *typical modeled household*, not a weight-blended average.

**Interpretation:** ResStock means, medians, and distributions answer "What does a household pay?" Totals answer "What does the selected stock pay in aggregate?"

### ComStock: per-row weights, pre-weighted bills

ComStock weights vary by building and by geography, and **the same `bldg_id` can appear on several rows**, one per county instance, each with its own weight. (Internally, every metadata row gets a unique `_row_uid` so these instances never collide.)

- **Loads are multiplied by weight *before* billing.** Each row's load profile is scaled by its weight before PySAM runs, so `annual_bill`, `annual_energy_kwh`, and `peak_demand_kw` on a ComStock results row are **weighted, stock-level quantities**: real-world dollars, kWh, and kW for all the buildings that row represents, not one building's bill.
- **Per-building figures are recovered by dividing the weight back out.** The app does this wherever a per-building statistic is shown:
  - Cost intensity: `$/ft² = annual_bill / (weight × sqft)`
  - Peak intensity: `W/ft² = peak_demand_kw × 1000 / (weight × sqft)`
  - Eligibility screening compares `annual_energy_kwh / weight` and `peak_demand_kw / weight` against a rate's window.
- **Totals are direct sums**, since the weighting is already included: `total_annual_bill = Σ annual_bill`, and floor area is `total_sqft = Σ (weight × sqft)`.
- **Tiny-weight rows are excluded up front.** Rows whose weighted floor area is 333 ft² or less are dropped before billing, because their very small weights otherwise produce unrealistic $/ft² intensities. The run log reports how many were excluded.

**Interpretation:** ComStock raw dollar figures are *stock* quantities. The comparable per-building lens is always the **$/ft² intensity**, which is what the app reports as means and medians. Never read a ComStock `annual_bill` as one building's bill.

> Nonlinear rate features at weighted scale
>
> Because ComStock loads are weight-scaled before billing, tier thresholds, demand charges, and fixed charges in the tariff are evaluated against the *aggregate* load of the represented buildings, not each building individually. For flat and TOU energy charges (linear in load) this is exact; for strongly tiered rates or per-meter fixed charges, per-building $/ft² intensities derived from weighted bills are approximations. Rows with weights near 1.0 are unaffected; be more cautious with high-weight rows under block-heavy tariffs.

### Preview sampling

**Fast preview** bills a stratified sample instead of the full selection (N models per building type stratum; configurable). To keep the numbers unbiased, each sampled row's weight is multiplied by its stratum's scale factor, `original stratum weight ÷ sampled stratum weight`, so:

- **Weighted totals remain unbiased estimates** of the full-run totals.
- **Means and medians are sample estimates.** Expect them to vary relative to a full run, especially in small strata.
- Fully kept strata get a scale of exactly 1.0 (no distortion).

Preview results are marked with a banner on the Results page and flagged in exports. Use preview to iterate on rate designs, then rerun without it for final numbers.

