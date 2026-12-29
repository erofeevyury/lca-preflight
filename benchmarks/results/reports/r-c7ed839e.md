# LCA Preflight report

**Status:** Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

| Run record | |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0, ruleset 0.1.0 (draft) |
| Date | 2026-12-29 |
| Assistant | Claude, model ID claude-sonnet-5-6 |
| Material given | Manuscript text `study.md` (abstract to conclusions, Tables 1–3) |
| Material missing | LCA model and inventory files, dataset list, laboratory and meter records. The manuscript refers to no supplement |
| Permission | Your own study; you state that your co-authors agree |
| Profile | Comparison: yes. Public comparative claim: yes once published (assumed from your plan to submit; the text says the audience is internal). Claimed frameworks: none. Attributional, process-based |
| Findings | Major 8 · Moderate 7 · Minor 6 · Notes 1 · Could not be assessed 2 |

No score and no accept or reject advice. These are points for the authors to check, not verdicts. The study claims no standard, so findings are labelled "good practice".

## Warnings

- A hosted assistant processed this text on its provider's computers. Clear or remove confidential or licensed data before further checks of this kind.
- The draft gives recipe quantities ("Recipes are the company's 2025 production recipes") and per-unit factors. Before submitting, check that the company clears them for publication and that your database licence allows printing the factors.

## Findings

### Major

#### F-001 · RC-02 Numbers, units and bases agree across the study · calculation error
Major · high confidence · good practice · Section 3.2 and Table 1 · related: GS-04
- Evidence: "Pods are sold in a polypropylene tub of 40 pods (tub and lid 92 g)." (3.2); "| Tub (PP) or bottle (HDPE) (g) | 0.92 | 5.50 | 3.20 (PP); 2.90 (HDPE) per kg |" (Table 1)
- Why it matters: 92 g / 40 = 2.30 g per wash, not 0.92 g (0.92 g would mean 100 pods per tub). With 2.30 g, the pod's packaging is 7.9 g CO2e (not 3.5), distribution 2.8 (not 2.7), end of life 21.5 (not 19.1) and the total 302.6 (not 295.6). Its lead over the liquid shrinks from 70.6 g (19.3 %) to 63.7 g (17.4 %). The error favours the pod.
- To fix: Check tub size and mass. If 40 pods and 92 g are right, correct Table 1 (tub and discarded plastic 2.30 g, transport 0.0175 tkm), Table 2, all four categories in Table 3, the sensitivity results (pod 159 and 305 g), the pod shares in 6.1 (64 % and 19 %), abstract and conclusions.
- Source: ILCD-PROV 7.4.2.9 I; 10.2 I

#### F-002 · RC-03 Abstract and conclusions match the reported results · calculation error
Major · high confidence · good practice · Abstract against Table 2 and Section 7 · related: RC-02
- Evidence: "Pods have a 29 % lower climate change impact per wash than the liquid" (Abstract); "the pod causes about 19 % less climate change impact than the liquid (296 against 366 g CO2e)" (7)
- Why it matters: (366.2 − 295.6) / 366.2 = 19.3 %. I could not derive 29 % from the reported totals; taking the pod as the base gives 23.9 %.
- To fix: Correct the abstract, using the value you get after resolving F-001 and F-003.
- Source: ILCD-PROV 10.2 I; 9.4 II

#### F-003 · GS-04 Compared systems are modelled on the same basis · potential inconsistency
Major · high confidence · good practice · Section 2.3 and Table 1 · related: IN-03
- Evidence: "Both products are used in the same machine programme (cotton, 40 °C), with the same load and the same water volume of 50 L." (2.3); "| Washing-machine electricity (kWh) | 0.51 | 0.62 | 0.38 per kWh |" (Table 1)
- Why it matters: The liquid uses 0.11 kWh (22 %) more than the pod under the same programme, load and water, with no explanation, number of runs or spread. That is 0.11 × 0.38 = 41.8 g CO2e, 59 % of the pod's 70.6 g lead. With equal electricity the lead would be 28.8 g (8.9 % at 0.51 kWh, 7.9 % at 0.62 kWh), or 21.9 g (6.7 % or 6.0 %) with F-001 also corrected.
- To fix: Report runs per product, their spread and the settings, and explain the difference (did cycle time, rinses or inlet temperature differ?). If you cannot, also show results with equal electricity.
- Source: ILCD-PROV 6.10 II; 9.4 I

#### F-004 · IN-05 Conclusions stay within the goal, scope and limitations · potential inconsistency
Major · high confidence · good practice · Section 7 against Sections 6.2 and 1 · related: GS-02, IN-02
- Evidence: "Because the ranking did not change in any sensitivity case, the advantage of the pod is robust to how households dose, and the company can expand pods without adding dosing guidance." (7); "the risk that households use two pods where one would do" (1)
- Why it matters: Neither sensitivity case changes the dose. Using your factors, with washing electricity and water unchanged, two pods against one 75 mL dose give 362.4 g against 366.2 g. With F-001 corrected they give 376.3 g, which **reverses the climate change ranking**. The two formats tie at an average of 2.06 pods per wash as reported, 1.86 with F-001, and 1.30 if washing electricity were also equal.
- To fix: Remove the robustness claim and the statement that no dosing guidance is needed, or run over- and under-dosing cases for both formats. Say whether one pod and 75 mL are label doses or observed household doses.
- Source: ILCD-PROV 9.4 I; LAURENT-2020 section 4.5

#### F-005 · GS-05 Public comparative claims carry the required safeguards · missing information
Major · medium confidence · good practice · Abstract, Sections 2.1 and 7 · related: GS-01
- Evidence: "No comparative claim will be made to the public" (2.1); "Pods have a 29 % lower climate change impact per wash than the liquid, and lower results in the other three categories." (Abstract)
- Looked in: 2.1, 4, 6.3 and 7 for a statement on overall environmental preference and on critical review
- Why it matters: A journal article is public, so the statement in 2.1 would no longer hold. The text does not say that four categories cannot show which product is environmentally preferable overall, or whether a critical review was done.
- To fix: Rewrite goal and audience for publication, state the coverage limit beside the claim, and say whether there was a critical review. Check the journal's own requirements for comparisons.
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

#### F-006 · IN-03 Differences between alternatives are supported · missing information
Major · high confidence · good practice · Section 6.2 · related: IN-02
- Evidence: "With a low-carbon electricity mix of 0.10 kg CO2e/kWh for the plant and the washing machine, the results fall to 152 g CO2e for the pod and 192 g CO2e for the liquid. Doubling the distribution distance raises them to 298 g and 375 g CO2e. The pod remains lower in both cases." (6.2)
- Why it matters: Neither case really challenges the ranking: both leave the pod's relative lead larger than in the base case (21.0 % and 20.5 % against 19.3 %). Both report climate change only, so the pod's lead in eutrophication (13 %), ecotoxicity (18 %) and water use (12.5 %) is untested. No uncertainty analysis is reported.
- To fix: Test what could close the gap (washing electricity, dose, tub mass, surfactant and solvent data) in all four categories, and add an uncertainty analysis or best and worst cases that vary shared parts together.
- Source: ILCD-PROV 6.10 III; 6.10 XII

#### F-007 · LI-03 Missing data, proxies and estimates are disclosed · missing information
Major · medium confidence · good practice · Section 3.2, End of life · related: LI-07, IA-01
- Evidence: "Wash water goes to a municipal treatment plant, modelled with the ecoinvent 3.10 dataset for treatment of average municipal sewage." (3.2); "discharges to water are the known concerns for detergents" (4)
- Looked in: 2.3, 2.4, 3.2, 4 and 6.3 for what happens to the ingredients and the film after the drain
- Why it matters: The only treatment data named are for average sewage, not these formulas. The wastewater climate burden is identical for both products (17.5 g CO2e each). The text does not say how surfactants, builders, solvents or PVOH film are removed, degraded or emitted, or whether CO2 from fossil-derived carbon is counted (2.4 covers biogenic CO2). The eutrophication and ecotoxicity comparison may miss what differs between the formulas. Raised from moderate because discharges to water are one of your stated concerns.
- To fix: Describe how each ingredient's fate is modelled. If it is not modelled, add it, or state that these results cannot reflect what is discharged.
- Source: ILCD-PROV 7.8 II; 7.8 VI

#### F-008 · RC-01 Enough is disclosed to repeat the study · missing information
Major · high confidence · good practice · Tables 1 and 3, Sections 5 and 7 · related: IN-01
- Evidence: "Climate change results per wash are broken down by stage in Table 2." (5); "| Ecotoxicity, freshwater | CTUe | 6.1 | 7.4 |" (Table 3); "Electricity for washing dominates both formats." (7)
- Why it matters: Table 1 holds only CO2e factors, and the other three categories have no stage or flow breakdown, so a reader cannot reproduce them or see what drives them. The dominance of washing electricity is shown for climate change only. Raised from moderate because three of four results cannot be repeated.
- To fix: Add contribution tables and the inventory or dataset-level factors for all four categories. Until then, limit the dominance statements to climate change.
- Source: ILCD-PROV 6.2.2 I; 10.2 III

### Moderate

#### F-009 · GS-03 Compared alternatives deliver the same function · missing information
Moderate · high confidence · good practice · Section 3.1 · related: none
- Evidence: "The company laboratory compared one pod with 75 mL of liquid on 16 stain types at 40 °C. Mean stain-removal scores differed by less than 1 point on a 100-point scale." (3.1)
- Why it matters: No protocol, replicates, water hardness, load, soil level, per-stain scores or statistics are given, although the functional unit specifies them in part ("medium-hard water", "normally soiled"). A mean over 16 stains can hide differences. Other functions, such as colour care or adjusting the dose to a smaller or dirtier load, are not discussed. Lowered from major because a test was done and reported.
- To fix: Report the test method and per-stain results with their spread, and say why other functions do not affect the comparison.
- Source: ILCD-PROV 6.10 VIII

#### F-010 · LI-06 Electricity modelling is stated and consistent · missing information
Moderate · high confidence · good practice · Section 3.2 · related: SB-03
- Evidence: "It is modelled with the national grid mix (0.38 kg CO2e/kWh)." (3.2)
- Looked in: title, abstract and Sections 1–7 for a country, market, grid year or electricity dataset
- Why it matters: No country of production or use is named, nor the year or source of 0.38, although washing electricity is 66 % and 64 % of the climate results. "European production" is mentioned for background datasets only.
- To fix: Name the countries of production and sale, the reference year, the dataset and the voltage level.
- Source: ILCD-PROV 10.3 IV

#### F-011 · LI-01 Data sources are traceable · insufficient transparency
Moderate · high confidence · good practice · Section 3.2 and Table 1 · related: none
- Evidence: "Ingredients and packaging are modelled with ecoinvent 3.10 market datasets" (3.2); "| Water supplied and treated (L) | 50 | 50 | 0.35 per m3 for each step |" (Table 1); "55 % is incinerated and 45 % recycled" (3.2)
- Why it matters: Individual datasets are not named (only the sewage one is described), the grid, transport, water and end-of-life factors and the 55/45 split have no source, and the carton masses have no basis. Please also check that the same 0.35 for water supply and sewage treatment is intended.
- To fix: Add a table of dataset names and regions, factor sources and derivations.
- Source: ILCD-PROV 10.3 IV

#### F-012 · IA-01 Impact categories and methods are named, versioned and fit the goal · missing information
Moderate · medium confidence · good practice · Section 4 · related: none
- Evidence: "These four were chosen because energy use, water use and discharges to water are the known concerns for detergents." (4); "Several ingredients are plant-derived (palm-kernel surfactants, glycerol)." (2.4); "The pod has the lower result in all four categories." (5)
- Why it matters: The categories left out are neither named nor justified. Plant-derived ingredients raise the question of land use, for example, and the result for these four says nothing about the rest. Lowered from major because a reason for the four is given.
- To fix: Name the omitted categories and justify each, ideally after a screening run of the full EF 3.1 set, and state the limit in the abstract.
- Source: ILCD-PROV 5.2 II; 6.7 VII

#### F-013 · LI-02 Data quality is assessed and the data are plausible · missing information
Moderate · medium confidence · good practice · Sections 2.2 and 2.5, Table 1 · related: none
- Evidence: "The reference flows are one pod of 24.0 g and 75 mL of liquid" (2.2); "Data quality is judged good for the foreground and fair for the background." (2.5)
- Looked in: 2.3, 2.4 and 3.2 for yields, rejects, film trim, plant waste, cleaning water and heat
- Why it matters: The ingredient masses in Table 1 add up exactly to the doses (24.0 g and 78.0 g), and no losses are listed. Are there really none? The quality ratings come with no criteria and no discussion of the main contributor, washing electricity.
- To fix: Report losses and other plant inputs, or justify leaving them out, and give the basis of the rating for each main contributor.
- Source: ILCD-PROV 7.4.2.11 I; 10.3 IV

#### F-014 · SB-02 Exclusions and cut-off rules are stated and justified · missing information
Moderate · high confidence · good practice · Section 2.3 · related: none
- Evidence: "Shopping trips by consumers are excluded." (2.3)
- Looked in: 2.3, 2.4, 2.5 and 6.3 for a cut-off rule, coverage, capital goods and infrastructure
- Why it matters: Shopping trips are dropped with no reason, there is no cut-off rule, coverage is stated only for ingredients, and plant equipment and infrastructure are not mentioned.
- To fix: Give a reason for every exclusion, state the cut-off rule and say whether infrastructure is included.
- Source: ILCD-PROV 7.2.3 I; 6.6 VIII

#### F-015 · IN-05 Conclusions stay within the goal, scope and limitations · missing information
Moderate · high confidence · good practice · Abstract and Section 7 · related: none
- Evidence: "The results support expanding the pod range." (Abstract); "We recommend expanding the pod range in 2027" (7); "Health and safety aspects of pods, such as accidental ingestion by children, are outside the scope of an LCA." (6.3)
- Why it matters: The recommendation appears without its limits (one recipe each, one machine and programme, four categories, no safety assessment). Lowered from major because Section 6.3 states most of them.
- To fix: Put the main limits beside the recommendation and present the LCA as one input to the decision.
- Source: ILCD-PROV 9.4 II

### Minor

#### F-016 · SB-01 The system boundary is stated and consistent across the study · missing information
Minor · medium confidence · good practice · Sections 2.3 and 3.2 · related: GS-04
- Evidence: "blending, pod forming and filling" (2.3); "0.010 kWh per kg for blending, 0.110 kWh per kg of pods for the forming and sealing machine, and 0.005 kWh per kg for plant overhead" (3.2)
- Why it matters: No energy is listed for filling, capping or labelling the liquid bottles, and the text does not say whether it is inside blending or overhead. Lowered from major because plant electricity is only about 1 g CO2e or less per wash.
- To fix: Say where bottling energy is counted, or add it.
- Source: ILCD-PROV 6.6 II

#### F-017 · LI-03 Missing data, proxies and estimates are disclosed · insufficient transparency
Minor · high confidence · good practice · Section 2.4 and Table 1 · related: none
- Evidence: "perfume, dye and preservative are grouped with the builders." (2.4); "| Builders and other (g) | 3.0 | 4.2 | 1.20 per kg |" (Table 1)
- Why it matters: One factor stands for different substances (propylene glycol and glycerol also share one), with no split or proxy named. The builders group is only 3.6 g and 5.0 g CO2e, but its share of ecotoxicity is not shown. Lowered from moderate because of the small climate share.
- To fix: Give each substance's mass and dataset or proxy.
- Source: ILCD-PROV 7.4.2.11 IV

#### F-018 · RC-01 Enough is disclosed to repeat the study · insufficient transparency
Minor · high confidence · good practice · Tables 1 and 2, Section 5 · related: none
- Evidence: "| Water-soluble PVOH film (g) | 1.2 | - | 3.10 per kg |" (Table 1); "For climate change the two formats have almost the same ingredient footprint" (5)
- Why it matters: The pod's 58.0 g for "Ingredients" includes the film (3.7 g), which the text never says. Counted as packaging, pod ingredients would be 54.2 g against 59.0 g, and pod packaging 7.2 g (before F-001).
- To fix: State where the film is counted.
- Source: ILCD-PROV 10.3 V

#### F-019 · IN-04 Completeness and consistency are checked and reported · missing information
Minor · high confidence · good practice · Section 6 · related: none
- Looked in: 2.5, 6.1, 6.2, 6.3 and 7
- Why it matters: No completeness check, and no consistency check across the two systems, is reported. Such a check is where F-001 and F-003 would surface.
- To fix: Add a short paragraph on both checks.
- Source: ILCD-PROV 9.3.2 I; 9.3.4 II

#### F-020 · GS-01 The goal of the study is stated · missing information
Minor · medium confidence · good practice · Whole manuscript · related: none
- Evidence: "collected by the company's sustainability team" (2.5)
- Looked in: title, abstract, Sections 1, 2 and 7 and the end of the text for funding and competing interests
- Why it matters: Goal, use and audience are stated, but this study of a company's own products has no funding or competing-interest statement. Lowered from moderate; separate journal statements may cover it.
- To fix: Add funding, commissioner and competing-interest statements.
- Source: ILCD-PROV 5.2 VII

#### F-021 · RC-04 Data and supplements are available as the study says · missing information
Minor · high confidence · good practice · Whole manuscript · related: none
- Looked in: all sections for a data availability statement or supplement
- Why it matters: The results rest on new primary data (recipes, meter readings, laboratory tests), and nothing says whether others can get them.
- To fix: Add a data availability statement; share the inventory as a spreadsheet or say what is confidential.
- Source: ILCD-PROV 10.3 I

### Notes

#### F-022 · LI-07 Biogenic carbon, storage and long-term emissions are handled openly · methodological choice
Note · high confidence · good practice · Section 2.4 · related: none
- Evidence: "Biogenic CO2 released when they degrade is not counted and the CO2 taken up by the crops is not deducted; land-use change emissions are included in the surfactant datasets." (2.4)
- Why it matters: Counting neither uptake nor release is a stated, consistent choice, not an error. But land-use change is mentioned only for surfactants, although glycerol is also plant-derived, and its amount is not shown. Lowered from major because the treatment is stated.
- To fix: Say whether the glycerol data include land-use change, and report land-use change separately.
- Source: ILCD-PROV 7.4.3.6 III

## Needs your judgement

- F-004: whether any claim about dosing can stay once dosing cases are run.
- F-005: whether the paper makes a comparative assertion and needs a critical review.
- F-006: which scenario ranges are realistic enough to test.
- F-009: whether the two formats are equivalent for users.
- F-013: whether the absence of production losses is realistic for your plant.
- F-015: how far the recommendation can go.
- F-022: whether to keep the biogenic carbon treatment.
- F-024: whether the measured values are plausible and representative.

## Could not be assessed

**F-023 · RC-02 Numbers, units and bases agree across the study** (note; related: IA-02)
- Where: Table 3, for example "| Eutrophication, freshwater | g P eq | 0.085 | 0.098 |", and the factors in Table 1.
- Missing: the inventory and factors behind the three non-climate categories, the dataset names, and ecoinvent 3.10 and EF 3.1 data. These values, the Table 1 factors and whether any emission lacks a characterisation factor were not checked.
- Provide: a model export with flows, datasets and results by stage for all four categories.

**F-024 · LI-02 Data quality is assessed and the data are plausible** (note; related: GS-03, GS-04)
- Where: Section 3.2, "Electricity and water use per cycle were measured on one front-loading machine".
- Missing: washing-cycle records, meter readings and stain-test results. The 0.51 and 0.62 kWh, the plant kWh per kg and the stain scores were not checked.
- Provide: the records, with number of runs and spread.

## Nothing found

- GS-06 The modelling approach is stated and applied consistently
- LI-04 Multifunctional processes are handled openly and consistently (no reason is given for the mass key, but the overhead it splits is about 0.05 g CO2e per pod)
- LI-05 Recycling and end-of-life modelling is stated and counts no benefit twice
- IA-04 Indicator results are not over-read

Nothing found does not mean correct.

## Skipped

- IA-03: no normalised, weighted or single-score results ("No normalisation or weighting was done.").

## Limits of this check

- Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.
- It checks reporting and internal consistency. It does not verify data against databases, recalculate the inventory or impacts, or check ISO conformity.
- Arithmetic: from Table 1 and Section 3.2, I reproduced the Table 2 stage values and totals (the rounded pod stages add to 295.7 against 295.6), the shares in 6.1, both sensitivity cases, the water contents and the dose masses. The alternative values in F-001, F-003 and F-004 are my own climate-only calculations with your factors. Rerun them in your model.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.

## Draft AI-use statement

For you to adapt to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
