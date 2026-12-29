# LCA Preflight checklist (draft, some checks not yet checked by the maintainer)

Draft of 29 December 2026. Generated from `rules/*.yaml`; do not edit by hand. 32 checks for attributional, process-based product LCA, including comparisons.

**Status: draft, not a release.** Checks not yet checked by the maintainer: 16.

How to use it: for each check that applies, tick it when the study passes, or note the problem and where it is. A choice of method is not an error: check that it is stated, justified and applied consistently. There is no score.

## Goal and scope

- [ ] **GS-01 The goal of the study is stated.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Find the intended application, the reasons for the study, the audience, who commissioned or funded it, and whether it compares systems in public.
  - Quote each element, or record where you looked (introduction, methods, funding and competing-interest statements).
  - If the study claims ILCD compliance, check that it names the goal situation (A, B, C1 or C2).
  - Acceptable: Research or method demonstration is a valid application if the study says so. Funding and other actors may appear in the journal's funding and competing-interest statements. A journal article that claims no standard need not name its audience or commissioner separately. If the study claims no standard, a missing funding or competing-interest statement alone is a note at most.
- [ ] **GS-02 Functional unit and reference flow are stated and used throughout.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote the functional unit and reference flow. Check the unit says what is provided, how much, for how long and how well, where these apply.
  - For a product whose performance changes with use or age (battery, solar panel, insulation), check the study considers the change and quantifies it where possible.
  - Check the reference flow is the amount of product that delivers the unit, with its assumptions (lifetime, losses, servings).
  - Compare the basis of results in tables, figures, abstract and conclusions with the stated unit, and check conversions.
  - If only a declared unit is used, check that the study says why.
  - Acceptable: A declared unit (for example 1 kg of a material) is acceptable where the application is not specified, if the study says so. More than one functional unit may be reported when a product has several uses.
- [ ] **GS-03 Compared alternatives deliver the same function.** Applies when: the study compares two or more products or systems. Requirement if the study claims ILCD compliance; otherwise good practice.
  - List the main and secondary functions of each alternative, including obvious ones the study leaves out (durability, service life, quality grade, recovered energy or material).
  - Check that the functional unit and reference flows make the alternatives equivalent in amount, performance and lifetime.
  - Check how any difference is handled (system expansion, substitution, a performance factor or a stated limitation).
  - Acceptable: Small differences in secondary functions can be acceptable if the study names them and explains why they do not matter. Products judged mainly by preference can be compared if the study says comparability depends on the user.
- [ ] **GS-04 Compared systems are modelled on the same basis.** Applies when: the study compares two or more products or systems. Requirement if the study claims ILCD compliance; otherwise good practice.
  - For each alternative, note the system boundary, co-product and end-of-life rules, electricity, background database and version, data years and main assumptions.
  - Flag differences that are not explained, or that favour one side.
  - Where a part is left out as identical, check that it really is the same in amount and kind.
  - Acceptable: Different data sources are acceptable if the study shows their quality is comparable or tests the effect. Truly identical parts may be left out of every alternative if the study says so.
- [ ] **GS-05 Public comparative claims carry the required safeguards.** Applies when: the study states that one product is better than or equal to another, in a text meant for the public. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote each claim of superiority or equality, including in the title and abstract.
  - Check the claim rests on impact assessment results, not only on inventory figures such as energy use or mass.
  - If only one or a few impact categories were assessed, check the study says the comparison cannot show overall environmental preference. For an ILCD study, check it also names other impacts found likely to matter.
  - Check that no weighting supports the claim, and that the study says whether a critical review was done. Do not count a journal's peer review as the critical review.
  - Report what is missing. Leave it to the author to decide whether the claim is a comparative assertion.
  - Acceptable: Scenario or method studies that make no claim about marketed products. A study that states internal use only and makes no public claim needs at most a note on what publication would require. A clear statement that the comparison covers climate change only and does not show overall preference. A comparison on one impact category may go further if it shows that other relevant impacts do not differ enough to change the conclusion.
- [ ] **GS-06 The modelling approach is stated and applied consistently.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Find whether the study calls itself attributional or consequential (or names an ILCD goal situation), or what its choices imply.
  - Check that the data mixes (average or marginal) and the treatment of co-products and end of life fit that approach.
  - If the study turns out to be consequential, stop. This version of the toolkit does not cover it.
  - Acceptable: Substitution inside an attributional model is accepted by some guidance, including ILCD for Situation A. A sensitivity scenario that uses another approach on purpose is not an inconsistency.

## System boundary

- [ ] **SB-01 The system boundary is stated and consistent across the study.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote the boundary (for example cradle to gate) and list the included life cycle stages.
  - Compare the diagram, the text, the inventory tables and the results. The same stages should appear.
  - Check that no conclusion claims effects for a stage outside the boundary.
  - For an ILCD study, check there is a system boundary diagram, which the guide requires.
  - If you cannot see the diagram, mark the diagram comparison 'cannot assess'.
  - Acceptable: Stages may be left out if the study says so and explains why (SB-02). A diagram may group processes that the text lists.
- [ ] **SB-02 Exclusions and cut-off rules are stated and justified.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - List what is left out (processes, flows, capital goods, infrastructure, services, packaging, transport, business travel).
  - Check for a cut-off rule, a reason for each exclusion and the coverage reached.
  - Check that missing data alone is not the reason for an exclusion. For an ILCD study, check the cut-off relates to overall environmental impact, not only to mass.
  - Compare the process description with the inventory for inputs that silently disappear.
  - Check that waste and waste water are followed through treatment to disposal, or that the study says where it stops and why.
  - For an ILCD comparison, check the cut-off is also met for mass and energy.
  - Acceptable: Excluding capital goods or infrastructure can be justified for the goal. A screening estimate showing that an input is minor is a valid reason.
- [ ] **SB-03 Time, place and technology coverage are stated and matched by the data.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote the intended geography, reference year and technology.
  - For the main datasets, note their region, year and technology.
  - Flag mismatches the study does not acknowledge, such as old data, another region or laboratory data presented as industrial.
  - Acceptable: Older or proxy data are acceptable if their representativeness is discussed or tested. Future or laboratory-scale studies are legitimate if labelled as such.
- [ ] **SB-04 Offsets and outside carbon credits are kept out of the results.** Applies when: the study mentions offsets, carbon credits, compensation, or carbon neutral or net zero results. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Find offsets, bought carbon credits and similar measures outside the system, including behind claims such as carbon neutral.
  - Check they are not inside the system boundary, not subtracted in the inventory or results, and not used to support a conclusion.
  - Acceptable: Credits for co-products or recovered energy modelled inside the system are not offsets (LI-04, LI-05). A note that offsets were bought is not a problem if no result or conclusion uses them. Green electricity certificates are an electricity modelling choice (LI-06), not offsets.

## Inventory

- [ ] **LI-01 Data sources are traceable.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - For foreground data, note how each value was obtained (measured, calculated, estimated or from literature), from whom and for which year.
  - For background data, find the database, its version and system model, and the datasets used for the main inputs.
  - List main inputs whose source cannot be traced. If the inventory is in a supplement you do not have, mark it 'cannot assess'.
  - Acceptable: Confidential data may be aggregated or withheld if the study says so. Dataset names may be listed in a supplement.
- [ ] **LI-02 Data quality is assessed and the data are plausible.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Check that data quality (technology, place, time, completeness, precision) is discussed for the main contributors.
  - Where the data allow, check that inputs and outputs balance in mass and energy and that values have a plausible size.
  - Raise doubts as questions for the author, not as verdicts.
  - Acceptable: A short qualitative discussion can be enough for a screening study. Balances may not close for good reasons, such as evaporation, if stated.
- [ ] **LI-03 Missing data, proxies and estimates are disclosed.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - List flows and processes filled with proxies, estimates or assumptions.
  - Check that each is named with its basis, and that remaining gaps are stated.
  - Check that missing values are not silently set to zero. Look for blank cells and unexplained zeros.
  - Acceptable: A true zero is fine if it is evident or explained. Named proxies are acceptable, and should be tested where they matter.
- [ ] **LI-04 Multifunctional processes are handled openly and consistently.** Applies when: a process or the system delivers more than one useful product or function (co-products, by-products, waste treatment with recovery). Requirement if the study claims ILCD compliance; otherwise good practice.
  - List the multifunctional processes.
  - For each, quote the method (subdivision, substitution or system expansion, or allocation and its key) and the reason.
  - Check that similar cases follow the same rule, that allocated shares add up to 100%, and that key values (prices, heating values) are given.
  - Where several methods are legitimate, do not call one of them wrong.
  - For an ILCD study, check the guide's order for its goal situation (subdivision first; then substitution in A, B and C1, or allocation in C2) and that any other route is explained.
  - For an ILCD study that allocates, check it looked for a physical cause first and says why none exists before using market value.
  - Acceptable: Several methods can be legitimate if stated, justified and applied consistently. A second method in a sensitivity analysis is good practice, not an inconsistency.
- [ ] **LI-05 Recycling and end-of-life modelling is stated and counts no benefit twice.** Applies when: the system uses recycled or recovered inputs, or recovers materials or energy. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote the approach for recycled inputs and for recovery at end of life (for example recycled content, a substitution credit, or a formula that shares the benefit).
  - Check that the same material does not get both a burden-free input and a full recovery credit without a stated rule.
  - Check that recovery rates, quality losses and the displaced product are given.
  - For an ILCD study in Situation A, B or C1, check recovery at end of life substitutes the avoided primary production. If the study allocates instead, check it says why substitution was not feasible and that this does not favour the studied product.
  - For an ILCD study in Situation C2, check recovery is handled by allocation.
  - Acceptable: Outside an ILCD claim, different approaches to recycling are legitimate if stated and applied consistently. Under ILCD, allocation is accepted where substitution was not feasible and allocation does not favour the studied product. Showing results with and without credits is good practice.
- [ ] **LI-06 Electricity modelling is stated and consistent.** Applies when: electricity is used in the foreground system or is a relevant contributor. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote the electricity mix (country or region, year, grid average or a specific supply) and any certificates, purchase agreements or on-site generation.
  - Check that alternatives and life cycle stages use consistent assumptions, and that any special supply is explained.
  - For an ILCD study in Situation A, B or C1, where supply of a type cannot be increased (hydropower in many countries), check that the market mix is used as far as possible, not one supplier's data.
  - Acceptable: On-site generation or a direct physical supply can be modelled with its own data if described. Showing results with both grid-average and contract-based electricity is good practice.
- [ ] **LI-07 Biogenic carbon, storage and long-term emissions are handled openly.** Applies when: the system includes biomass, land use or land use change, carbon stored in products or landfill, or emissions after 100 years. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote how biogenic carbon uptake and release are counted, and whether land use change emissions are included.
  - Check that any credit for storage or delayed emissions is declared, justified by the goal, and shown with and without the credit.
  - Check that emissions after 100 years are reported separately where relevant, for example from landfill.
  - Judge a gap by whether it could change a result or conclusion. Where it clearly cannot, report it as a note.
  - Acceptable: Some guidance counts neither uptake nor release. This can be legitimate if stated and consistent, but the ILCD guide asks for uptake to be inventoried. Outside an ILCD claim, land use change may be left out where the study explains why; ILCD asks for direct land use change to be inventoried where the impact method needs it.
- [ ] **LI-08 Field emissions are modelled for farm and forest products.** Applies when: the study models crop growing, livestock on land, forestry or other managed land, or a farm crop or feed is a main input. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Find how emissions to air and water from applied fertilisers and agrochemicals are estimated, and quote the method or model.
  - Check that nitrogen and phosphorus losses are covered (for example nitrous oxide, ammonia, nitrate, phosphate).
  - For an ILCD study, check only the amounts leaving the site are counted as emissions to air or water.
  - For bought crops or feed, check the dataset is named so a reader can tell whether it includes field emissions.
  - Acceptable: A named background dataset that already includes field emissions. Emissions that would occur without land management need not be counted. Outside an ILCD claim, a stated database convention, such as counting applied pesticide as an emission to farm soil, is not a problem.

## Impact assessment

- [ ] **IA-01 Impact categories and methods are named, versioned and fit the goal.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - List the impact categories, indicators and methods with their versions.
  - Check that they fit the goal and the product's likely main impacts, and that left-out categories are named and justified.
  - If the study says it covers climate change only, do not flag other categories as missing. Check it says this cannot show overall environmental performance.
  - Acceptable: A study that covers climate change only, on purpose, and states that limit. A sector rule may fix the categories; the study should name it.
- [ ] **IA-02 Characterisation factors and the climate metric are stated.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - For climate change, find the source of the global warming potentials and the time horizon.
  - Check that changed, added or regionalised factors are listed with their source and reason.
  - For an ILCD study that changes or regionalises factors, check it shows they differ significantly from the generic ones and presents both.
  - Check whether important flows without a factor are reported.
  - Acceptable: Older warming potentials may be required by a programme or used to compare with earlier work, if stated. One statement in the methods can cover the whole study.
- [ ] **IA-03 Normalisation and weighting are disclosed and kept separate.** Applies when: the study reports normalised, weighted or single-score results. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote the normalisation and weighting sets and their sources.
  - Check that characterised results are also reported, and that categories are not added without a stated weighting.
  - Check that conclusions do not rest only on weighted results without saying so. For public comparisons see GS-05.
  - Acceptable: Single scores can support internal decisions where the characterised results are also shown.
- [ ] **IA-04 Indicator results are not over-read.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Check statements that compare or add results from different impact categories.
  - Check that indicator results are not presented as actual damage, exceeded limits or risk.
  - Check that endpoint results come with midpoint results.
  - Acceptable: Statements across categories that rest on a named normalisation or weighting step. Relative comparisons within one category. An endpoint method with no midpoint step can be reported without midpoint results.

## Interpretation

- [ ] **IN-01 The main contributors and choices are identified.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Find the contribution analysis. Note which stages, processes and flows drive each main result, and which choices matter.
  - Check that the discussion and conclusions focus on those drivers.
  - Acceptable: Contributions may be shown in a figure or in the supplement.
- [ ] **IN-02 Sensitivity and uncertainty are addressed for what drives the results.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - List the data, assumptions and choices that most influence the results (from IN-01 and the inventory rules).
  - Check that each is tested (scenario or sensitivity analysis) or its uncertainty is discussed.
  - Check that the study says what the analysis could not cover, for example uncertainty from model assumptions.
  - Acceptable: Numeric uncertainty analysis is not always possible. Without comparisons, scenarios and a qualitative discussion can be enough. A screening study may test key parameters only, if it says so.
- [ ] **IN-03 Differences between alternatives are supported.** Applies when: the study compares two or more products or systems. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote each claim that one alternative is better, worse or equal.
  - Check that scenarios or uncertainty analysis show the difference holds, ideally with shared parts varied together.
  - Flag claims of equality made only because a difference is small or untested.
  - Acceptable: For ILCD, uncertainty calculations may be skipped only if they were already used to set the best and worst cases. Outside ILCD, large differences that hold across reasonable best and worst cases may not need statistics.
- [ ] **IN-04 Completeness and consistency are checked and reported.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Look for a completeness check (coverage against the cut-off, missing flows, mass or energy balance).
  - Look for a consistency check (methods, data quality and assumptions across stages and alternatives).
  - Report if a check is missing, and report inconsistencies that the study does not discuss.
  - Acceptable: A journal article may fold these checks into its discussion. Count them when they are clearly there.
- [ ] **IN-05 Conclusions stay within the goal, scope and limitations.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - List conclusions and recommendations, including those in the abstract and highlights.
  - Check that each follows from reported results and stays within the product, place, time and technology studied.
  - Check that the main limitations appear with the key message, not only in a late section.
  - Acceptable: Outlook statements clearly labelled as hypotheses for further work.

## Reporting and consistency

- [ ] **RC-01 Enough is disclosed to repeat the study.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Check that assumptions, main inputs and outputs per unit process, data sources and calculation steps are given in the text or supplement.
  - If a cited supplement or repository was not provided, mark it 'cannot assess' and say what is needed.
  - List steps a reader could not repeat, for example how a transport distance or a yield was derived.
  - For an ILCD study, check that the full inventory results are included, which the guide requires.
  - Acceptable: Confidential or licensed values may be withheld if the study says so and gives what it can. Outside ILCD, a journal article need not print full inventory results if foreground data let others repeat the work.
- [ ] **RC-02 Numbers, units and bases agree across the study.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Recompute totals and percentages from the reported parts and show the arithmetic.
  - Compare the same quantity across abstract, text, tables, figures and supplement.
  - Check units and prefixes (kg and t, g and mg, per-unit bases).
  - Allow for rounding.
  - Acceptable: Small differences from rounding. Values read from a figure are approximate.
- [ ] **RC-03 Abstract and conclusions match the reported results.** Every study. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Compare claims in the title, highlights, abstract and conclusions with the results.
  - Check that the direction, size, categories covered and conditions (scenario) match.
  - Acceptable: Abstracts may round and summarise, but direction and conditions must still match.
- [ ] **RC-04 Data and supplements are available as the study says.** Every study. Good practice.
  - Find the data availability statement and each reference to supplementary material.
  - If the supplement was provided, check that it holds what the text says it holds.
  - Note whether the inventory is offered in a reusable form, for example a spreadsheet or a repository with a DOI.
  - Acceptable: Confidential or licensed data may not be shared; the statement should say so. In a report that is not a journal draft, a missing data availability statement alone is a note at most.
- [ ] **RC-05 A stated critical review can be traced.** Applies when: the study says it was critically or externally reviewed, or claims ILCD compliance. Requirement if the study claims ILCD compliance; otherwise good practice.
  - Quote what the study says about critical review.
  - If it says it was reviewed, check the reviewers and their affiliations are named, and the review report and responses are included or located.
  - For an ILCD claim with no word on review, report a note. Whether a review is required depends on the ILCD review schemes, which this toolkit does not check.
  - Do not count journal peer review as a critical review.
  - Acceptable: A study that claims no review and no ILCD compliance need not mention one (for public comparisons see GS-05).

---

Sources: European Commission, Joint Research Centre (2010), *ILCD Handbook: General guide for Life Cycle Assessment, provisions and action steps* (EUR 24378 EN), © European Union; Laurent et al. (2020), *Journal of Industrial Ecology* 24(5). The checks are worded for this toolkit. Page references are in `rules/`. This checklist does not show conformity with ISO 14040 or ISO 14044.
