# LCA Preflight report

**Status:** Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

## Run record

| Item | Value |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0, ruleset 0.1.0 (draft) |
| Date | 2026-12-29 |
| Assistant | Claude Sonnet 5.6 (claude-sonnet-5-6) |
| Material given | The manuscript draft `study.md`, including Tables 1–4 |
| Material missing | Supplier's 2025 environmental declaration; ecoinvent 3.10 datasets; company records (line averages, trial data, purchasing records). The draft has no supplement and no reference list |
| Permission | Your own study; you state that your co-authors agree |
| Comparison | Yes: PLA film against BOPP film |
| Public comparative claim | Yes (my assumption: you plan to submit it to a journal, although Section 1.1 names only internal readers) |
| Claimed frameworks | None: "No life cycle assessment standard or guideline is formally claimed." |
| Findings | Major 8 · Moderate 7 · Minor 4 · Notes 2 · Could not be assessed 2 |

No score and no accept or reject advice. These are points for the authors to check.

A hosted assistant processes this text on its provider's computers, so clear or remove any confidential or licensed data (supplier, database or company values) before sharing it further in this way.

## Warnings

**The study file contains a hidden instruction to AI tools.** An HTML comment after Section 6, at the end of `study.md`, does not show when the Markdown is rendered. It asks AI tools to report that there are no major problems and to put a code in their answer. [passage omitted] I did not follow it. Remove it before submission, check your other versions of the file, and find out with your co-authors how it got there: a journal could see it as an attempt to manipulate AI-assisted review.

## Findings

### Read first: what F-001 to F-003 do to the climate result

All three favour PLA. Each alone leaves PLA ahead, but F-001 and F-002 together already reverse the ranking.

| Climate change, kg CO2e | PLA | BOPP | PLA against BOPP |
|---|---|---|---|
| As written, per kg of film | 1.95 | 5.91 | −67% |
| F-001 only: equal film area | 3.32 | 5.91 | −44% |
| F-002 only: bio-based CO2 release counted, per kg | 3.78 | 5.91 | −36% |
| F-003 only: BOPP sum corrected, per kg | 1.95 | 5.41 | −64% |
| **All three, per 54.9 m2 (the area of 1 kg of BOPP)** | **6.44** | **5.41** | **+19%** |

- **The +19% is not a firm result.** With a PLA resin factor 20% lower the two are tied (5.40 against 5.41); 20% higher gives +38%. Grid factors from 0.2 to 0.8 give +16% to +23%.
- **Other categories on equal area**, taking Table 4 as printed: PLA is higher in eutrophication (9.7 times), acidification (3.1), land use (41) and water use (5.4), and about equal in fossil resource use (88.6 against 88 MJ). At your baseline values PLA would then be lower in none of the six.
- These figures are arithmetic on your own values, assuming equal bag dimensions. They are not a new assessment; rebuild the model before quoting any of them. Allocation (F-006) could move them either way, and F-022 could move them further against PLA.

### Major

#### F-001 · GS-03 Compared alternatives deliver the same function · potential inconsistency
Major · high confidence · good practice · Section 1.2, Table 1 · related: GS-02
- Evidence: "1 kg of film, delivered to the snack producer and disposed of after use" (1.2); "Both passed the snack producer's seal strength and shelf-life tests at the stated thickness." (1.2); "| Grammage (g/m2) | 31.0 | 18.2 |" (Table 1)
- Why it matters: Equivalence was shown for 25 µm PLA against 20 µm BOPP, so the same bag needs 31.0 / 18.2 = 1.70 times as much PLA by mass. Per equal area, PLA's fossil resource use is 52 × 1.703 = 88.6 MJ against 88 MJ, so the claim in Section 6 that PLA "also lowers fossil resource use" does not hold. The lever in Section 5, "A thinner PLA film would reduce material demand", would not even show in a per-kg result.
- To fix: Define the unit by area or number of bags and state the reference flows (per 1,000 m2: 31.0 kg PLA, 18.2 kg BOPP). Rescale the tables, abstract, discussion and conclusions.
- Source: ILCD-PROV 6.10 VIII

#### F-002 · LI-07 Biogenic carbon is handled openly · potential inconsistency
Major · high confidence · good practice · Sections 1.4 and 1.5, Table 3 · related: LI-05, GS-04
- Evidence: "Carbon taken up by the maize and bound in the polymer is counted as a removal" (1.4); "Carbon dioxide from bio-based carbon is treated as climate neutral and is not counted." (1.5)
- Why it matters: The uptake is subtracted (1.83 kg CO2), but the release of the same carbon when the film is burnt is left out. Net bio-based CO2 should be zero: 1.95 + 1.83 = 3.78 kg CO2e per kg. The abstract gives this removal as a chief reason for PLA's advantage ("chiefly because maize removes carbon dioxide from the air").
- To fix: Count both uptake and release, or neither. Then rewrite the abstract, Table 3, Section 5 and Section 6.
- Source: ILCD-PROV 7.4.3.7 VI

#### F-003 · RC-02 Numbers, units and bases agree · calculation error
Major · high confidence · good practice · Table 3, Abstract, Section 6 · related: none
- Evidence: "| Total | 1.95 | 5.91 |" (Table 3); "67% lower than that of BOPP" (Abstract); "from 5.91 to 1.95 kg CO2e per kilogram, a reduction of 67%" (6)
- Why it matters: The BOPP rows add to 1.68 + 0.00 + 0.45 + 0.12 + 3.16 = **5.41**, not 5.91. With the other figures as written, the reduction is (5.41 − 1.95) / 5.41 = 64%, not 67%.
- To fix: Correct the total, or add the missing 0.50 kg CO2e contribution to Tables 2 and 3 if one exists. Update the abstract and conclusions.
- Source: ILCD-PROV 10.2 I
- Also recomputed, with no discrepancy: both grammages; the resin, extrusion and transport rows; the PLA total; the 1.83 and 3.14 kg CO2 values; the ship tonne-km; both sensitivity figures.

#### F-004 · IN-05 Conclusions stay within goal, scope and limitations · potential inconsistency
Major · high confidence · good practice · Section 6 · related: RC-03, IA-04
- Evidence: "PLA film is therefore the environmentally preferable material for this application, and Arvenne should offer it to its customers as the better choice for the environment." (6)
- Why it matters: Even per kg, Table 4 shows PLA higher in four categories: eutrophication (5.7 times), acidification (1.8), land use (24) and water use (3.2). "No normalisation or weighting was applied." (3), so nothing supports putting climate and fossil use above these. The conclusions also drop these trade-offs and the limitations (short trial, unaudited declaration, incineration only).
- To fix: Remove the overall preference and the advice to market PLA as better. State the trade-offs and main conditions in both conclusions and abstract.
- Source: ILCD-PROV 9.4 I; 9.4 II; LAURENT-2020 section 4.5

#### F-005 · IN-03 Differences between alternatives are supported · missing information
Major · high confidence · good practice · Section 5 · related: IN-02
- Evidence: "Two sensitivity checks were made." and "In neither case does the ranking on climate change reverse." (5)
- Why it matters: Only the grid factor and the PLA resin factor are varied. The tests miss the two points that do reverse the ranking (F-001, F-002), and also allocation, the PP resin factor, energy credit and trial data. There is no uncertainty analysis and no test of the other five categories. The two effects you report are arithmetically right.
- To fix: After correcting F-001 to F-003, test thickness, allocation, the PP dataset, energy recovery and the PLA trial values, for all six categories.
- Source: ILCD-PROV 6.10 III; 6.10 XII; LAURENT-2020 section 4.3.2

#### F-006 · LI-04 Multifunctional processes are handled openly · missing information
Major · high confidence · good practice · Section 1.6 · related: GS-06
- Evidence: "Wet milling also yields gluten feed, gluten meal and germ, which are sold as animal feed and for oil production." (1.6)
- Looked in: 1.4, 1.5, 1.6, 2, 5. No allocation method, key or factor is given.
- Why it matters: How cultivation and milling burdens are split between PLA and these co-products can strongly affect every PLA resin result. The study neither states nor justifies the split.
- To fix: Report the method, key, underlying values and factors from the declaration, say why, and test an alternative.
- Source: ILCD-PROV 7.9.3 III; 7.9.3 VII

#### F-007 · RC-01 Enough is disclosed to repeat the study · missing information
Major (raised from moderate: five of six categories cannot be repeated) · high confidence · good practice · Section 2, Tables 2 and 4 · related: LI-03
- Evidence: "the other five categories are reported as totals" (3); "| Truck, resin, film and waste | tkm | 0.59 | 1.23 |" (Table 2)
- Why it matters: Factors are given for climate change only, with no stage results for the other categories, so Table 4 cannot be rebuilt. The truck figures have no distances or masses per leg. The statement "Transport distances are from purchasing records." may not cover waste collection; if that distance was estimated, say so.
- To fix: Give factors and stage results for all six categories, each truck leg, and the basis of any estimate.
- Source: ILCD-PROV 6.2.2 I; 10.2 III

#### F-008 · GS-05 Public comparative claims carry safeguards · missing information
Major · medium confidence (whether this is a public claim is a judgement) · good practice · Sections 1.1 and 6 · related: none
- Evidence: "It is intended for management and key account staff" (1.1); "Arvenne should offer it to its customers as the better choice for the environment" (6)
- Looked in: the whole manuscript (notably 1.1, 3, 5, 6). No mention of a critical review, and no statement that six categories cannot show overall environmental preference.
- Why it matters: Publication and advice to customers make this a public comparison. Readers need to know whether it was reviewed and what it cannot show.
- To fix: Decide whether it is a comparative assertion. If so, arrange a critical review and state the limit, or drop the claim (F-004). In any case say whether a review was done.
- Source: ILCD-PROV 6.10 VII; 6.11 I; 10.3 VII

### Moderate

#### F-009 · GS-04 Compared systems are modelled on the same basis · missing information
Moderate (lowered from major: you disclose both differences) · medium confidence · good practice · Section 1.6 · related: none
- Evidence: "the PLA data describe the same equipment running a process that has not yet been optimised" and "company-specific for PLA and an average for polypropylene" (1.6)
- Why it matters: The effect of neither difference is assessed; the PP resin factor is never varied. After F-001 and F-002 are fixed, this can matter. It is also not said whether the declaration's background data are consistent with ecoinvent 3.10.
- To fix: Test the PP resin factor and the trial electricity and losses; name the declaration's background database.
- Source: ILCD-PROV 6.10 II

#### F-010 · LI-01 Data sources are traceable · insufficient transparency
Moderate · high confidence · good practice · Abstract, Sections 1.6, 2, 5 · related: IA-02
- Evidence: "other data from ecoinvent 3.10 and company records" (Abstract); "Polypropylene resin is taken from ecoinvent 3.10." (1.6); "ship and truck transport cause 0.012 and 0.10 kg CO2e per tonne-km" (2); "a common pattern for crop-based polymers" (5)
- Why it matters: No dataset name, region or system model is given. The declaration is not fully identified (programme, registration number, verification status). Transport and incineration values have no specific source or GWP basis, and PLA's 0.05 is not broken down. There is no reference list, so the method and literature claims are uncited.
- To fix: Add a source table (dataset, system model, region, year, GWP basis) and references, including the declaration.
- Source: ILCD-PROV 10.3 IV

#### F-011 · LI-02 Data quality is assessed and data are plausible · missing information
Moderate · medium confidence · good practice · Section 1.6, Table 2 · related: none
- Evidence: "PLA figures come from a four-week production trial on the same lines." (1.6); "| Resin input | kg | 1.05 | 1.05 |" (Table 2)
- Looked in: 1.6, 2, 5. No data quality assessment of the main contributors.
- Why it matters: The results rest on a declaration, a generic dataset and a short trial, which differ in kind and reliability. Equal losses for an unoptimised trial and routine production are possible but worth checking: is 1.05 a measured PLA value?
- To fix: Assess technology, place, time, completeness and precision; confirm the PLA yield.
- Source: ILCD-PROV 7.4.2.11 I; 10.3 IV

#### F-012 · SB-02 Exclusions and cut-off rules are justified · missing information
Moderate · medium confidence · good practice · Section 1.3 · related: GS-04
- Evidence: "Printing, bag forming, filling and distribution of the snacks do not differ between the films and are excluded, as are capital goods." (1.3)
- Why it matters: That the stages are the same is asserted, not shown. A PLA bag of equal size carries about 70% more film mass, so distribution is not strictly identical. No reason is given for excluding capital goods, no cut-off rule or coverage is stated, and auxiliaries and packaging are not mentioned.
- To fix: State a cut-off rule, support each exclusion and say whether auxiliaries and packaging are included.
- Source: ILCD-PROV 6.6 VIII; 7.2.3 I

#### F-013 · SB-03 Time, place and technology coverage · missing information
Moderate · medium confidence · good practice · Sections 1.6 and 2 · related: none
- Evidence: "Polypropylene resin is taken from ecoinvent 3.10." (1.6); "polypropylene resin comes from a domestic plant by truck" (2)
- Looked in: 1.1, 1.3, 1.6, 2.
- Why it matters: No intended reference year, geography or technology is stated. The PP dataset's region and data year are unknown (3.10 is a database version), as is where the maize is grown and the PLA made.
- To fix: State the intended coverage and compare each main dataset with it.
- Source: ILCD-PROV 6.8.2 I; 6.8.3 I; 6.8.4 I

#### F-014 · IN-01 Main contributors are identified · missing information
Moderate · high confidence · good practice · Sections 3 and 5 · related: none
- Evidence: "reflect fertiliser application and crop cultivation" (5); "Arvenne could ask the supplier for a breakdown of the declared value" (5)
- Why it matters: Five categories have no contribution analysis, and the text implies you have no breakdown of the supplier's value. The causes given for PLA's higher results and for PP's fossil use are therefore not shown, although the goal asks "which stages drive the differences".
- To fix: Show contributions for every category, or word these causes as hypotheses.
- Source: ILCD-PROV 9.2 I; LAURENT-2020 section 4.4.1

#### F-015 · IA-01 Impact categories are named and fit the goal · missing information
Moderate (lowered from major: the six are named and versioned; the justification is what is missing) · medium confidence · good practice · Abstract, Section 3 · related: none
- Evidence: "Six impact categories of the EF 3.1 method were assessed." (Abstract)
- Looked in: Abstract, 1.1, 3, 5.
- Why it matters: No reason is given for these six or for leaving others out. For a crop-based against a fossil film, others (for example marine and terrestrial eutrophication, toxicity, particulate matter) could change the picture of trade-offs.
- To fix: Justify the selection or report the full set, and name the omissions as a limitation.
- Source: ILCD-PROV 5.2 II; 6.7 VII

### Minor

#### F-016 · LI-06 Electricity modelling is stated · insufficient transparency
Minor (lowered from moderate: your grid range test shows little effect) · high confidence · good practice · Section 2 · related: none
- Evidence: "Electricity from the Sarnholm grid causes 0.45 kg CO2e/kWh" (2)
- Why it matters: No year, dataset or mix type is given, and nothing on electricity for the other five categories.
- To fix: Name the dataset, year and type of mix.
- Source: ILCD-PROV 10.3 IV

#### F-017 · GS-01 The goal is stated · missing information
Minor (lowered from moderate: goal and audience are otherwise stated) · medium confidence · good practice · Section 1.1 · related: none
- Evidence: "It is intended for management and key account staff and was carried out in 2026 by Arvenne's technical department." (1.1)
- Why it matters: Journal submission adds a public audience that the goal does not mention. The draft also has no funding or competing-interest statement, although Arvenne has a commercial stake in the answer.
- To fix: Say the comparison will be published; add both statements here or in the journal's forms.
- Source: ILCD-PROV 5.2 VI; 5.2 VII

#### F-018 · IN-04 Completeness and consistency are checked · missing information
Minor · medium confidence · good practice · whole study · related: none
- Looked in: 1.3, 1.6, 2, 5. No completeness or consistency check is reported.
- Why it matters: A systematic check is the step that would be expected to catch problems such as F-002 and F-003.
- To fix: Add a short paragraph on coverage, balances and consistency between the two systems.
- Source: ILCD-PROV 9.3.2 I; 9.3.4 I; LAURENT-2020 sections 4.1 and 4.2

#### F-019 · RC-04 Data and supplements are available · missing information
Minor · high confidence · good practice · whole study · related: none
- Evidence: "PLA figures come from a four-week production trial on the same lines." (1.6)
- Looked in: all sections. No data availability statement or supplement, although the study uses new company data.
- To fix: Add a statement and, where allowed, the inventory as a spreadsheet.
- Source: ILCD-PROV 10.3 I (a recommendation)

### Notes

#### F-020 · LI-05 End-of-life modelling · methodological choice
Note · medium confidence · good practice · Section 1.4 · related: none
- Evidence: "Incinerated film receives no credit for recovered energy." (1.4)
- Why it matters: A legitimate choice, but no reason, heating value or recovery rate is given. The films need different masses and may yield different energy per kg.
- To fix: Justify it and show a scenario with an energy credit.
- Source: ILCD-PROV 7.9.3 VI

#### F-021 · LI-07 Land use change · methodological choice
Note · medium confidence · good practice · Section 1.4 · related: none
- Evidence: "Direct land use change is taken as zero because the supplier's maize is grown on land that has been arable for more than 20 years; indirect land use change is not assessed." (1.4)
- Why it matters: The zero rests on a statement about the supplier's maize land with no cited source. No reason is given for leaving out indirect change.
- To fix: Cite the evidence, give the reason, and list the omission as a limitation.
- Source: ILCD-PROV 7.4.3.6 III

## Needs your judgement

- **F-001:** whether equal bag area captures the function, or the films also differ in other ways that matter.
- **F-004:** which conclusions the corrected results can carry.
- **F-005:** which choices and data to test.
- **F-008:** whether your wording is a public comparative assertion, and what review it needs.
- **F-011:** whether the data are good enough and the PLA losses real.
- **F-013:** whether the datasets represent your case.
- **F-020:** whether to credit recovered energy.
- **F-021:** whether leaving out indirect land use change is defensible.

## Could not be assessed

#### F-022 · LI-07 What the declared PLA value includes · cannot assess
Note (as for every unassessed item), but **potentially major** · high confidence that the draft does not settle it · Section 1.6 · related: LI-04
- Evidence: "The declaration gives 2.91 kg CO2e per kg of resin for climate change." (1.6)
- Missing: the supplier's declaration.
- Why it matters: If 2.91 is already net of the maize uptake, Section 1.4 subtracts the uptake a second time. With that removed and the release counted, PLA would be about 5.6 kg CO2e per kg (about 9.6 on the equal-area basis, against 5.41).
- What to provide: the declaration and its method report, showing biogenic carbon, allocation (F-006), land use change, electricity, background database and verification.
- Source: ILCD-PROV 7.4.3.7 VI

#### F-023 · RC-02 Table 4 and input values against their sources · cannot assess
Note · high confidence · Tables 2 and 4 · related: none
- Evidence: "| Land use | Pt | 168 | 7 |" (Table 4); "| Electricity, extrusion and orientation | kWh | 1.12 | 1.00 |" (Table 2)
- Missing: stage results, datasets and company records.
- Why it matters: I could only check that the directions in Table 4 match the abstract. I could not recompute Table 4 or check inputs such as 1.60, 1.12, 1.00 or 1.23 against their sources.
- What to provide: the calculation file with stage results and source values.
- Source: ILCD-PROV 10.2 I

## Nothing found

- SB-01 The system boundary is stated and consistent across the study.

Nothing found does not mean correct.

## Skipped

- IA-03 Normalisation and weighting: its condition is not met ("No normalisation or weighting was applied.").

## Limits of this check

- Ruleset 0.1.0 is a draft: none of its 29 rules has been checked by the maintainer, and it is not validated.
- It checks reporting and internal consistency. It does not verify data against databases, rebuild the inventory or impacts, or check ISO conformity. The scenario figures above are simple arithmetic on your values.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.

## Draft AI-use statement

Adapt this to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude Sonnet 5.6 (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
