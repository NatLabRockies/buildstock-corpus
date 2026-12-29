<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/how_to_guides/bric_rate_impact_calculator.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/how_to_guides/bric_rate_impact_calculator.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/how_to_guides/bric_rate_impact_calculator.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/resources/how_to_guides/bric_rate_impact_calculator.md | section: Workflow walkthrough | lines: 36-88 -->
## Workflow walkthrough

The app is a six-step workflow shown as a stepper across the top of the page: **1 Dataset → 2 Geography → 3 Building Filters → 4 Energy Rates → 5 Run → 6 Results**. Completed steps show a ✓ in the stepper. Use the **Next →** and **← Back** buttons at the bottom of each page to move through the workflow (Next is disabled until the current step has what it needs), or click any step in the stepper or in the sidebar's **Workflow** panel to jump directly to it.

Selections on most steps apply immediately. The Geography step's selection is applied, and building metadata downloaded, when you click **Next** or the page's **Apply selections** button. Progress is saved into a *project* (a folder under your output directory containing `config.json` and the rate definitions), which can be reloaded from the sidebar later. Loading a project jumps you to the first unfinished step.

### Step 1: Dataset
Pick the dataset type (ResStock or ComStock) and release, and select the baseline plus the upgrade scenarios to analyze. Scenario names are fetched from the release's measure documentation.

### Step 2: Geography
Select states, counties, or PUMAs on the map. **ComStock requires a county-level selection**: its usable metadata is published per county (PUMA selections are ignored for ComStock), and every load profile download is scoped to your selection. The selection is applied, and the building metadata downloaded, when you click **Next**. The page's **Apply selections** button does the same and lets you preview the applicability table without leaving the step.

### Step 3: Building Filters
Filter the building stock by characteristics: building type, heating fuel, vintage, floor area, HVAC type, income bin (ResStock), annual electricity consumption, and any additional `in.*` metadata columns you add. The **Matching Buildings** metric shows how many building models survive your filters. A warning appears below 30 models (see [Interpreting results](#interpreting-results)).

### Step 4: Energy Rates
Build the rate library by fetching URDB tariffs by utility or label, or by constructing flat, time-of-use (TOU), tiered, or demand rates in the editor.

To add URDB rates:
1.	Open the **Search URDB** tab and type part of a utility's name.
2.	Pick the utility, adjust the search filters (sector, service type, effective date, default rates only), and click **Search Rates**.
3.	In the results table, check the box in the **Select** column for each rate you want to add. You can select several at once. The **Label** column links to each rate's page on OpenEI.
4.	The selected rates are listed under **Rates to add**. Click **Add selected rates** to fetch them into the project.

URDB often lists several versions of a tariff under the same name. If a selected rate's name is already in the library, the new one is added as `<name> (<URDB label>)` so neither is overwritten.

Then assign one **or more** electricity rates to each scenario with the per-scenario multiselect. The first rate you pick for a scenario is its primary rate. Any additional rates bill that scenario again (a rate sweep) and populate the Rate Comparison matrix; runtime scales with the total number of rate assignments. Pick **All Configured Rates** to bill a scenario under every rate at once. Optionally, assign fuel rates per scenario and fuel.

At least one scenario must have an assigned electricity rate before **Next** unlocks, and the Run step warns when some scenarios are still unassigned.

In-progress entries in the rate editors are not preserved if you navigate to another step before adding the rate.

### Step 5: Run
Review the configuration summary and upgrade applicability, optionally enable **Fast preview** (a stratified sample; see [Preview sampling](#preview-sampling)), and start the run. The pipeline:

1.	Loads and filters metadata for your selection.
2.	Downloads the needed 15-minute load profiles from OEDI. These are cached on disk, so reruns only fetch what's missing.
3.	Bills every building × scenario × rate through PySAM (electricity) and the fuel rate expressions.
4.	Flags rate eligibility and joins building characteristics onto the results.

Runs can be canceled, and progress, per-phase timing, and an activity log are shown live. When the run finishes, a **View Results →** button takes you straight to the Results step.

### Step 6: Results
Interactive charts, tables, and exports, covered in detail in [Interpreting results](#interpreting-results). Results are also written to `<project>/results/bill_results.csv` automatically.

### The sidebar
The sidebar shows a **Workflow** panel with one line per step, a completion mark, and a summary of your selections; click any line to jump to that step. Below it, **Setup** holds the data directory and OpenEI API key (expanded automatically until a key is stored), and **Project** holds the project name and the controls for loading an existing project.

### Stopping the app
Click **Quit app** at the bottom of the sidebar, then **Quit** to confirm, to stop the app. You can then close the browser tab.

Closing every browser tab also stops the app automatically after **2 minutes**, which is long enough to survive a page reload or a brief disconnect. The app will not stop while a run is in progress; it waits until the run finishes. Pressing `Ctrl+C` in the terminal also works. To keep the app running with no tab open (for example, when hosting it for several users), set the environment variable `BRIC_NO_AUTO_EXIT=1` before starting it.

