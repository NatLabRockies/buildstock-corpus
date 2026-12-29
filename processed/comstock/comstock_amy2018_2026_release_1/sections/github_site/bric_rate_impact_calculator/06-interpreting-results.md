<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/bric_rate_impact_calculator.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/bric_rate_impact_calculator.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/bric_rate_impact_calculator.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/bric_rate_impact_calculator.md | section: Interpreting results | lines: 133-202 -->
## Interpreting results

All statistics on the Results page respect three global controls at the top:

- **Energy Sources pills**: which bill components (Electricity, Natural Gas, Propane, Fuel Oil) feed the summary, distribution, and savings statistics. Electricity-specific sections (components, monthly profile, peak, rate comparison) always use electricity regardless.
- **Rate eligibility toggle**: when the assigned rate declares a peak-demand (kW) or monthly-consumption (kWh) applicability window and some buildings fall outside it, a warning reports the weighted share, and a toggle lets you exclude them from every statistic. Buildings are *flagged, not silently dropped*; you decide.
- **Guardrail banners**: a preview-run notice and a small-sample warning (below 30 building models, weighted statistics are unreliable).

With a rate sweep configured, **every section except Rate Comparison shows the primary (assigned) rate only**. The multi-rate views are the Mean Annual Electricity Bill chart, the Electricity Bill Distribution, the Monthly Electricity Bill Profile, and the Rate Comparison matrix.

### Bill Summary

Three views:

- **Total bill**: a per-scenario table over the selected energy sources. For ResStock: mean and median per-household bill, weighted total, and dwelling units. For ComStock: mean and median $/ft², weighted total dollars, and total ft².
- **By fuel**: a stacked bar of per-source mean bills, showing how much of the bill each fuel contributes per scenario.
- **By charge component**: a stacked bar decomposing the *electricity* bill into Fixed, Energy, Demand, and Minimum charges (from PySAM). Use this to see *why* a rate design changes bills, such as a TOU rate shifting dollars from energy to demand charges. Fuel bills are not decomposed.

### Rate Comparison (rate sweep only)

The scenario × rate matrix, in two views:

- **Mean bill**: mean electricity bill ($ or $/ft²) for each scenario under each rate. Compare *across a row* to see the rate design's impact on the same building stock and measure.
- **Mean savings**: **same-rate-baseline** savings, meaning the baseline under rate R minus the upgrade under rate R. This answers *"What does this measure save under this rate design?"* It deliberately does **not** mix rates; the cross-rate question ("What happens if customers also switch rates?") is read from the Mean bill view instead.

### Mean Annual Electricity Bill

A bar chart with bars grouped by scenario and colored by rate. Every rate a scenario was billed under appears. Electricity only.

### Electricity Bill Distribution

Box-and-whisker plots per scenario (and per rate, when a sweep is configured), on per-building values: $/ft² for ComStock, $ for ResStock.

- Boxes span Q1–Q3 with a median tick; whiskers extend to the most extreme values within **1.5 × IQR** of the quartiles (Tukey convention).
- **Outliers are hidden by default** for rendering speed. Enable *Show outliers* to draw the individual points beyond the whiskers.
- A wide box or long whiskers mean the rate or measure affects customers very unevenly. Check the savings histogram and segment breakout to find out who sits where.

### Monthly Electricity Bill Profile

Mean monthly electricity bill per scenario (and per scenario–rate combination under a sweep; use the multiselect to declutter). The seasonal shape reveals rate–load interactions, such as a demand-heavy tariff spiking in cooling months or an envelope measure flattening winter bills. Fuel bills are annual only and never appear here.

### Bill Savings

Shown when a baseline and at least one upgrade are present. **Sign convention: positive savings mean the upgrade is cheaper than the baseline.** Savings compare each scenario *under its own assigned rate*. If you assigned different rates to the baseline and the upgrade, the savings include both the measure effect and the rate change. That is the point of the tool; use the Rate Comparison matrix to isolate the measure effect under a fixed rate.

- **Winners/losers line**: weighted shares of buildings that *save* (more than $1/yr), *increase* (savings below −$1/yr), or are *neutral* (within ±$1). A measure with positive mean savings can still leave 30% of customers paying more, so this line is the fastest equity check on the page.
- **Average / Total toggle**: Average shows per-building mean and median savings ($/ft² for ComStock) plus mean and median **percent savings** (relative to each building's own baseline bill). Total shows weighted aggregate dollar savings across the represented stock.
- **Savings histogram**: the full distribution, weighted by buildings represented. Look for mass below zero (bill increases) and long tails.
- **Break out savings by**: groups savings by a categorical building characteristic (vintage, building type, heating fuel, income bin, and so on) to find which segments a program should target. Segments with fewer than 30 models are flagged as unreliable.

### Peak Demand

Mean electricity peak demand per scenario, with the change vs. baseline: **W/ft²** for ComStock (per-building intensity) and **kW per dwelling** for ResStock. This is the maximum of PySAM's monthly peaks, the quantity demand charges are billed on, which makes it useful alongside the "By charge component" view when evaluating demand-based tariffs.

### Energy Burden (ResStock only)

Household energy bills as a share of income, using the selected energy sources and the dataset's binned income characteristic (`in.income_recs_2020`). Each bin maps to a point estimate: the bin midpoint, half the bound for "<20000", and 1.25 × the bound for "150000+". "Not Available" households are excluded. Thresholds follow DOE Low-Income Energy Affordability Data (LEAD) conventions: **high burden is 6% or more** and **severe burden is 10% or more** of income. The table reports mean and median burden and the weighted share of households above each threshold, per scenario, with the change vs. baseline.

Burden is a *ratio of two estimates* (modeled bills ÷ binned-income midpoints), so treat threshold shares as indicative, not precise. The measure of interest is usually the *change* in high and severe shares between scenarios.

### Upgrade vs. Baseline Comparison

Per-upgrade expanders comparing each upgrade against the baseline, with an **applicability** filter. Upgrades don't apply to every building; for example, a heat pump measure doesn't apply to buildings that already have one. Non-applicable buildings are billed using their **baseline load profile under the upgrade scenario's rate**, so for them, any bill change is purely a rate effect. Toggle "Applicable buildings only" to isolate the measure's effect on the buildings it actually affects; the box plots split applicable vs. not applicable.

### Export

- **Download Results CSV**: the full per-building × scenario × rate frame (see the [units cheat sheet](#units-cheat-sheet) for column meanings).
- **Download HTML Report**: a self-contained, shareable report with the run configuration, headline tables, and interactive charts. It needs an internet connection when opened, to load the chart library.
- **Save to Output Directory**: writes results and the rate JSON files into the project folder.

