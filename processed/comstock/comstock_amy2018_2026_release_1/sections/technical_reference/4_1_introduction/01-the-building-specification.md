<!-- comstock comstock_amy2018_2026_release_1 | technical_reference | documentation/reference_doc/4_1_introduction.tex | status: site_page | source_url: https://github.com/NatLabRockies/ComStock/blob/59c1110c58b007070b94cc27e17b805eca817c47/documentation/reference_doc/4_1_introduction.tex | publication_url: https://natlabrockies.github.io/ComStock.github.io/assets/files/comstock_reference_documentation_2026_1.pdf | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: technical_reference/documentation/reference_doc/4_1_introduction.md | section: The Building Specification | lines: 14-40 -->
## The Building Specification

Every ComStock model is generated from a single building specification that is assembled at run time and handed to ComStock-Typical (Section “ComStock-Typical and OpenStudio-Standards”). The specification has two sources. The first is a building type definition, maintained with the ComStock source code, that records everything ComStock asserts about a building type that the space type data does not already carry. The second is the set of sampled characteristics for the individual model. The two are merged into one specification, which the library validates before it modifies the model.

A building type definition contains:

- **Space type ratios**: The space types that compose the building and the fraction of floor area each occupies (Section “Space Type Ratios”). A building type may carry several entries, keyed by building subtype and by template family, so that, for example, a large office with a data center and one without, or a school built to a pre-2004 code and one built to a later code, can have different compositions. Each entry may also flag a space type as the *default* (which absorbs floor area released when a very small space type is dropped), as the *circulation* space type (which is placed as a double-loaded corridor), as having no geometry of its own, or as having its own story height or window-to-wall ratio.

- **Form defaults**: The aspect ratio, window-to-wall ratio, story height, and, where it differs, first-story height that apply when a sampled characteristic does not override them.

- **Constructions**: The exterior wall, roof, and floor construction types and any surface-level construction selections, by template family, that select assemblies from the standards construction data. A set of construction defaults shared by every building type is merged beneath the building type’s own entries.

- **Overrides**: Building-type-specific departures from the space type data, grouped by family: thermostat overrides (for example, no unoccupied setbacks anywhere in a hospital), schedule overrides (a nurses station that keeps its own hours rather than the building’s, a patient room with a lower lighting base), occupancy overrides (a hospital cafeteria denser than a restaurant dining room), service water heating overrides (a hospital kitchen that draws far less hot water per square foot than a restaurant kitchen), exhaust overrides, and load overrides. Each override names a space type, or the wildcard that matches every space type, and states only the fields it changes.

At run time, the sampled characteristics are expanded into the same specification: floor area, number of stories, aspect ratio, window-to-wall ratio, rotation, climate zone, weather file and design days, HVAC system type, weekday and weekend hours of operation, thermostat setpoints and setbacks, lighting and plug load base-to-peak ratios, wall construction type, interior lighting technology generation, service water heating fuel, and refrigeration technology level. Several of these enter as additional overrides rather than as post-processing of a finished model: the sampled setpoints and setbacks become thermostat overrides, and the sampled base-to-peak ratios become schedule overrides, both applied before any schedule or thermostat is built. A building that mixes building types—a strip mall with a restaurant, for example—is specified as a floor-area-weighted mix of two building type definitions, and the overrides of every building type in the mix are carried along.

Because the loads are keyed on the space type, most of what formerly distinguished one building type from another is now a consequence of its space type composition. Building type still determines the HVAC system type distributions (Section “HVAC System Types Probability Distributions”), the infiltration coefficients (Section “Infiltration Coefficients”), elevator counts, whether the service water heating loop recirculates, kitchen cooking equipment counts, refrigeration equipment, and the construction types named in the definition. Everything else—occupant density, lighting, plug and process loads, outdoor air, exhaust, water draws, thermostat setpoints, and schedules—comes from the space type, modified only by the overrides listed above.

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-resstock" class="csl-entry">

Wilson, Eric J., Craig B. Christensen, Scott G. Horowitz, Joseph J. Robertson, and Jeffrey B. Maguire. 2017. *Energy Efficiency Potential in the u.s. Single-Family Housing Stock*. National Renewable Energy Laboratory. <https://doi.org/10.2172/1414819>.

</div>

</div>
