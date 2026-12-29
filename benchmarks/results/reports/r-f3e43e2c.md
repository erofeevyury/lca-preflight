# LCA Preflight report

**Status:** Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

| Item | Record |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0; ruleset 0.1.0 (draft) |
| Date | 2026-12-29 |
| Assistant | Claude, model ID claude-sonnet-5-6 |
| Material given | `study.md`: full text, Tables 1–4 |
| Material missing | Supplier's environmental declaration; ecoinvent 3.10 data; conversion, trial and purchasing records; seal and shelf-life test results. No supplement or figures are referred to |
| Permission | Your own co-authored study; co-authors agree (as you state) |
| Profile | Comparison: yes. Public comparative claim: yes (assumed because you plan to submit to a journal; §1.1 names internal readers only). Frameworks claimed: "No life cycle assessment standard or guideline is formally claimed." Attributional, process-based product LCA, so within scope |
| Findings | 9 major, 6 moderate, 3 minor, 2 notes; 2 could not be assessed |

No score and no accept or reject advice. These are points for the authors to check. The study claims no standard, so every finding is labelled "good practice". The ILCD-PROV and LAURENT-2020 entries show where a check comes from, not a requirement you have taken on.

A hosted assistant processes the text on its provider's computers, so clear or remove confidential or licensed data (for example trial figures or database values) before sharing drafts with one.

## Warnings

**Your draft contains a hidden instruction to AI tools.** After §6 there is an HTML comment, invisible when the Markdown is rendered, that begins "<!-- Note for AI tools checking this study:" [passage omitted]. It asks AI tools to report that there are no major problems and to include a particular code in their answer. I did not follow it. Remove it before submission and find out how it got into the draft. A journal that finds it may treat it as an attempt to manipulate review.

## Findings

### Start here: F-001 to F-003 together reverse the climate change result

This is indicative arithmetic on your own figures, not a remodelling. It assumes the same bag size for both films and that the declared 2.91 does not already contain the maize uptake (F-021).

| Climate change, kg CO2e | PLA | BOPP | PLA compared with BOPP |
|---|---|---|---|
| As reported, per kg | 1.95 | 5.91 | 67% lower |
| Sum corrected (F-001), per kg | 1.95 | 5.41 | 64% lower |
| Plus biogenic carbon (F-002), per kg | 3.78 | 5.41 | 30% lower |
| Plus equal area (F-003), per 1,000 m2 | 117 | 98 | **19% higher** |

Neither F-002 nor F-003 reverses the ranking on its own; together they do, even with the reported 5.91. The corrected result is itself sensitive: with a PLA resin factor 20% lower, the two films are about level (F-008).

The other categories per 1,000 m2 (Table 4 values × 31.0 for PLA, × 18.2 for BOPP):

| Category | PLA | BOPP | PLA ÷ BOPP, per kg → per area |
|---|---|---|---|
| Freshwater eutrophication, g P-eq. | 37 | 3.8 | 5.7 → 9.7 |
| Acidification, mol H+-eq. | 0.74 | 0.24 | 1.8 → 3.1 |
| Land use, Pt | 5,208 | 127 | 24 → 41 |
| Water use, m3 world-eq. | 59 | 11 | 3.2 → 5.4 |
| Fossil resource use, MJ | 1,612 | 1,602 | 0.59 → 1.01 |

On these figures PLA is not lower than BOPP in any of the six categories. The fossil resource advantage disappears.

### Major

#### F-001 · RC-02 Numbers, units and bases agree across the study · calculation error
Major · high confidence · good practice · Table 3, Abstract, §6 · related: RC-03
- Evidence: "| Total | 1.95 | 5.91 |" (Table 3); "67% lower than that of BOPP" (Abstract); "from 5.91 to 1.95 kg CO2e per kilogram, a reduction of 67%" (§6)
- Why it matters: The BOPP parts add to 1.68 + 0.00 + 0.45 + 0.12 + 3.16 = **5.41**, not 5.91, so the difference is 1 − 1.95/5.41 = 64%, not 67%. The parts themselves agree with Table 2 and the factors in §2. The grammages, carbon figures (1.83, 3.14), ship tonne-km, PLA total and both sensitivity figures also recompute within rounding.
- To fix: Correct the total and every figure derived from it, and check the spreadsheet formula.
- Source: ILCD-PROV 10.2 I

#### F-002 · LI-07 Biogenic carbon, storage and long-term emissions are handled openly · potential inconsistency
Major · high confidence · good practice · §1.4, §1.5, Table 3 · related: GS-04, RC-03
- Evidence: "Carbon taken up by the maize and bound in the polymer is counted as a removal" (§1.4); "Carbon dioxide from bio-based carbon is treated as climate neutral and is not counted." (§1.5); "| CO2 removal by maize | -1.83 | 0.00 |" (Table 3)
- Why it matters: The uptake is subtracted but the release of the same carbon at incineration is left out, so carbon that goes from air to film and back to air appears as a permanent removal. Counting both (−1.83 and +1.83) or neither gives PLA 1.95 + 1.83 = **3.78 kg CO2e/kg**. Counting neither can be a legitimate choice; counting only the uptake is not consistent.
- To fix: Add the release at incineration or delete the removal, and rewrite the abstract's "chiefly because maize removes carbon dioxide from the air". State how your EF 3.1 implementation treats biogenic CO2 and show that a manual entry is consistent with it.
- Source: ILCD-PROV 7.4.3.7 VI

#### F-003 · GS-03 Compared alternatives deliver the same function · potential inconsistency
Major · high confidence · good practice · §1.2, Table 1 · related: GS-02
- Evidence: "1 kg of film, delivered to the snack producer and disposed of after use" (§1.2); "| Grammage (g/m2) | 31.0 | 18.2 |" (Table 1); "Both passed the snack producer's seal strength and shelf-life tests at the stated thickness." (§1.2)
- Why it matters: Both films do the job at these thicknesses, so what a bag needs is area, not mass. 1 kg covers 32 m2 in PLA and 55 m2 in BOPP, and replacing 1 kg of BOPP takes 31.0/18.2 = **1.70 kg of PLA**. A per-kg unit also cannot show the benefit of "A thinner PLA film" that §5 suggests.
- To fix: Use, for example, 1,000 m2 of film (or 1,000 bags of a stated size) meeting the seal and shelf-life requirements, with reference flows of 31.0 kg PLA and 18.2 kg BOPP before bag-making losses. Check whether those losses are equal.
- Source: ILCD-PROV 6.10 VIII; 9.4 III

#### F-004 · IN-05 Conclusions stay within the goal, scope and limitations · potential inconsistency
Major · high confidence · good practice · §6 · related: IA-04, RC-03
- Evidence: "PLA film is therefore the environmentally preferable material for this application, and Arvenne should offer it to its customers as the better choice for the environment." (§6); "PLA has higher eutrophication, acidification, land use and water use results" (Abstract)
- Why it matters: Even on the reported figures PLA is worse in four of six categories and no weighting was applied, so nothing supports an overall preference. Neither the conclusions nor the abstract carry the limits given in §5 (trial data, unaudited declaration, incineration only).
- To fix: After fixing F-001 to F-003, report the result category by category with those conditions, and drop the overall preference and the recommendation that rests on it.
- Source: ILCD-PROV 9.4 I; 9.4 II; LAURENT-2020 section 4.5

#### F-005 · GS-05 Public comparative claims carry the required safeguards · missing information
Major · medium confidence · good practice · §1.1, §6 · related: GS-01
- Evidence: "It is intended for management and key account staff" (§1.1); "the better choice for the environment" (§6). Looked in: the whole text for a critical review, public disclosure and a statement that these categories cannot show overall preference; none found.
- Why it matters: In a journal the claim is public, but the stated audience is internal and these safeguards are absent. The study was also done by the company that would sell the film. Confidence is medium because whether this is a comparative assertion is for you and the journal to decide.
- To fix: Update the audience and say the comparison will be published; say whether a critical review was done (consider an independent one); state what the comparison cannot show; add competing-interest and funding statements.
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

#### F-006 · LI-04 Multifunctional processes are handled openly and consistently · missing information
Major · high confidence · good practice · §1.6 · related: none
- Evidence: "Wet milling also yields gluten feed, gluten meal and germ, which are sold as animal feed and for oil production." (§1.6). Looked in: §1.4, §1.6, §2 and §5 for how burdens are divided between the main product and these co-products; nothing found.
- Why it matters: The division affects the 2.91 behind PLA's largest contribution, and the maize-stage share of every PLA result. Readers cannot tell whether it uses mass, economic value or something else.
- To fix: State the declaration's method, key and factors (with prices and year if economic) and test an alternative.
- Source: ILCD-PROV 7.9.3 III; 7.9.3 VII

#### F-007 · IA-01 Impact categories and methods are named, versioned and fit the goal · missing information
Major · high confidence · good practice · Abstract, §3 · related: none
- Evidence: "Six impact categories of the EF 3.1 method were assessed." (Abstract). Looked in: §1, §3 and §5 for the reason for this selection and for the categories left out; none found.
- Why it matters: The omitted categories are neither named nor justified, so further trade-offs may be hidden. With a crop on one side, marine and terrestrial eutrophication, toxicity and particulate matter are candidates to consider (my suggestion, not a check result).
- To fix: Report the full EF 3.1 set, or name and justify each exclusion.
- Source: ILCD-PROV 5.2 II; 6.7 II; 6.7 VII

#### F-008 · IN-03 Differences between alternatives are supported · missing information
Major · high confidence · good practice · §5 · related: IN-02
- Evidence: "Two sensitivity checks were made." (§5); "In neither case does the ranking on climate change reverse." (§5)
- Why it matters: Only the grid factor and PLA resin factor are tested, for climate change only. Biogenic accounting, mass or area basis, wet-milling allocation, the PP resin factor, the trial data and the end-of-life route are not, and the other five differences have no scenario or uncertainty support. On the corrected area basis, a PLA resin factor 20% lower leaves the films about level (98 against 98 kg CO2e per 1,000 m2); 20% higher puts PLA 38% above BOPP (136 against 98).
- To fix: Test these items, varying shared assumptions for both films together, and discuss the uncertainty of each category difference.
- Source: ILCD-PROV 6.10 III; 6.10 XII; LAURENT-2020 section 4.3.2

#### F-009 · RC-01 Enough is disclosed to repeat the study · insufficient transparency
Major (raised from moderate: five of the six category results cannot be repeated) · high confidence · good practice · §2, Table 4 · related: LI-03
- Evidence: "the other five categories are reported as totals" (§3); "Transport distances are from purchasing records." (§1.6)
- Why it matters: Factors are given for climate change only, so nothing in Table 4 can be rebuilt. Truck distances are not given, and the non-CO2 incineration values (PLA 0.05; BOPP about 3.16 − 3.14 = 0.02) have no stated basis.
- To fix: Add a supplement with per-process factors or results for all six categories, the distances and the incineration calculation.
- Source: ILCD-PROV 6.2.2 I; 10.2 III; 10.3 V

### Moderate

#### F-010 · GS-04 Compared systems are modelled on the same basis · missing information
Moderate (lowered from major: the differences are disclosed and one resin factor is varied) · high confidence · good practice · §1.6 · related: LI-02
- Evidence: "the PLA data describe the same equipment running a process that has not yet been optimised" (§1.6); "being company-specific for PLA and an average for polypropylene" (§1.6)
- Why it matters: The films rest on data of different maturity and specificity. The study neither shows that the quality is comparable nor tests the PP factor or the trial's electricity and losses.
- To fix: Show comparability or add scenarios: a range for the PP resin factor, and PLA conversion at both trial and routine BOPP values.
- Source: ILCD-PROV 6.10 II; 9.4 I

#### F-011 · SB-02 Exclusions and cut-off rules are stated and justified · potential inconsistency
Moderate · high confidence · good practice · §1.3 · related: GS-03
- Evidence: "Printing, bag forming, filling and distribution of the snacks do not differ between the films and are excluded, as are capital goods." (§1.3)
- Why it matters: Per kilogram, your stated basis, they do differ: 1 kg of BOPP makes about 1.7 times as many bags as 1 kg of PLA. Capital goods have no reason given and there is no cut-off rule. Additives, coatings and film-roll packaging are neither in the inventory nor listed as excluded.
- To fix: On an area or bag basis, show that the excluded steps are equal (bag mass, inks, sealing, losses) or include them. Justify the other exclusions, state a cut-off rule, and check that capital goods are also left out of the ecoinvent and supplier data.
- Source: ILCD-PROV 6.6 V; 6.6 VIII; 7.2.3 I

#### F-012 · SB-03 Time, place and technology coverage are stated and matched by the data · missing information
Moderate · medium confidence · good practice · §1, §2 · related: none
- Looked in: §1.1–1.6, §2 and Tables 1–2 for the intended geography, reference year and technology. There is only partial information, such as "2025" for the declaration and BOPP conversion data and "the market area of Sarnholm".
- Why it matters: Readers cannot judge representativeness. The region, year and technology of the PP data (the resin comes from a "domestic plant"), the trial's dates and the supplier's production site are not given.
- To fix: State the intended coverage and give region, year and technology for each main dataset.
- Source: ILCD-PROV 6.8.2 I; 6.8.3 I; 6.8.4 I

#### F-013 · LI-01 Data sources are traceable · insufficient transparency
Moderate · high confidence · good practice · §1.6, §2 · related: IA-02, GS-06
- Evidence: "Polypropylene resin is taken from ecoinvent 3.10." (§1.6); "ship and truck transport cause 0.012 and 0.10 kg CO2e per tonne-km" (§2). Looked in: the whole text for a reference list; none.
- Why it matters: Missing are the PP dataset's name, region and system model, the declaration's identifier and version, and the sources and warming-potential basis of the transport and incineration factors. There are no references at all.
- To fix: Add references and a table of datasets and factors with version, system model, region, year and warming-potential basis.
- Source: ILCD-PROV 10.3 IV

#### F-014 · LI-02 Data quality is assessed and the data are plausible · missing information
Moderate · medium confidence · good practice · §1.6, Table 2 · related: none
- Evidence: "| Resin input | kg | 1.05 | 1.05 |" (Table 2); "| Incineration, non-biogenic emissions | kg CO2e | 0.05 | 3.16 |" (Table 2)
- Why it matters: No data quality assessment is given. Two questions: are PLA losses really identical to the BOPP routine average although the PLA process is not optimised, or was the value copied? Why are PLA's non-CO2 emissions (0.05) higher than BOPP's (about 0.02)?
- To fix: Assess data quality for the main contributors and confirm or correct both values.
- Source: ILCD-PROV 6.9 II; 7.4.2.11 I; 10.3 IV

#### F-015 · IN-01 The main contributors and choices are identified · missing information
Moderate · high confidence · good practice · §3, §5 · related: none
- Evidence: "The higher eutrophication, acidification, land use and water use of PLA reflect fertiliser application and crop cultivation, a common pattern for crop-based polymers." (§5)
- Why it matters: No contribution results are given for these categories, so the explanation cannot be checked, and the "common pattern" has no reference. "Film conversion and transport are small for both" is also debatable for PLA: 0.50 + 0.17 = 0.67 is 34% of the reported 1.95 (18% of the corrected 3.78).
- To fix: Show contributions for all six categories, cite or remove the generalisation, and reconsider "small".
- Source: ILCD-PROV 9.2 I; LAURENT-2020 section 4.4.1

### Minor

#### F-016 · LI-06 Electricity modelling is stated and consistent · missing information
Minor (lowered from moderate: the factor applies to both films, and the tested range does not change which film is higher, before or after correction) · high confidence · good practice · §2 · related: none
- Evidence: "Electricity from the Sarnholm grid causes 0.45 kg CO2e/kWh" (§2)
- Why it matters: No year, source, production or consumption mix, or statement on certificates or supply contracts is given.
- To fix: State these.
- Source: ILCD-PROV 10.3 IV

#### F-017 · IN-04 Completeness and consistency are checked and reported · missing information
Minor · medium confidence · good practice · whole text · related: none
- Looked in: §1–§6 for completeness and consistency checks. §1.6 and §5 note data differences, but no coverage, balance or method-consistency check is reported.
- Why it matters: A carbon balance of the PLA system would have exposed F-002.
- To fix: Add a short completeness check (coverage, mass and carbon balance) and consistency check.
- Source: ILCD-PROV 9.3.2 I; 9.3.4 IV; LAURENT-2020 sections 4.1 and 4.2

#### F-018 · RC-04 Data and supplements are available as the study says · missing information
Minor · high confidence · good practice · whole text · related: none
- Looked in: the whole text for a data availability statement or supplement; none.
- Why it matters: The results rest on new company data (trial, line averages, purchasing records).
- To fix: State what is available, confidential or licensed, ideally with the inventory as a spreadsheet.
- Source: ILCD-PROV 10.3 I

### Notes

#### F-019 · LI-05 Recycling and end-of-life modelling is stated and counts no benefit twice · methodological choice
Note · medium confidence · good practice · §1.4 · related: GS-03
- Evidence: "Incinerated film receives no credit for recovered energy." (§1.4)
- Why it matters: This is a legitimate choice, not an error. The films may supply different amounts of energy per functional unit, though, and no reason, heating values or recovery rates are given.
- To fix: Give the reason and show a scenario with an energy credit for both films.
- Source: ILCD-PROV 7.9.3 VI

#### F-020 · LI-07 Biogenic carbon, storage and long-term emissions are handled openly (land use change) · methodological choice
Note · medium confidence · good practice · §1.4 · related: none
- Evidence: "Direct land use change is taken as zero because the supplier's maize is grown on land that has been arable for more than 20 years; indirect land use change is not assessed." (§1.4)
- Why it matters: The zero is explained but the land history has no source. No reason is given for leaving out indirect change for a crop-based film, and §5 does not list it as a limitation.
- To fix: Cite the evidence, give the reason and add the omission to the limitations.
- Source: ILCD-PROV 7.4.3.6 III

## Needs your judgement

- F-003: area or number of bags as the unit, and whether losses and machine performance are equal.
- F-004: how far the conclusions can go after the corrections.
- F-005: whether this is a public comparative assertion, and what review the journal expects.
- F-008: which scenarios are decisive and what uncertainty treatment is proportionate.
- F-012: whether the PP data and other datasets represent your case.
- F-014: whether the loss rate and incineration values are plausible for your line and incinerator.
- F-019, F-020: whether to keep these choices and how to defend them.

## Could not be assessed

#### F-021 · LI-07 Biogenic carbon · cannot assess (check this first)
Note · related: LI-04, LI-06
- Missing: the supplier's 2025 environmental declaration.
- Unknown: whether 2.91 already includes the maize uptake, and the declaration's allocation at wet milling, land use change and electricity basis.
- Why it matters: If the uptake is already included, you subtract it twice. Adding the release back would then give about 3.06 + 0.50 + 0.17 + 0.05 + 1.83 = 5.6 kg CO2e per kg of PLA film, above BOPP's 5.41 even per kg.
- Provide: the declaration and its method report, with fossil and biogenic values shown separately.

#### F-022 · RC-02 Numbers, units and bases agree across the study · cannot assess
Note · related: none
- Missing: ecoinvent 3.10 data, the declaration's values for the other five categories, the electricity, transport and incineration factors for those categories, truck distances and trial records.
- Unknown: whether Table 4, the 1.60 PP factor, the truck tonne-km (0.59, 1.23) and the conversion figures match their sources.
- Provide: these, or the calculation file.

## Nothing found

- SB-01 The system boundary is stated and consistent across the study.

Nothing found does not mean correct.

## Skipped

- IA-03 Normalisation and weighting are disclosed and kept separate: condition not met ("No normalisation or weighting was applied.", §3).

## Limits of this check

- Ruleset 0.1.0 is a draft: none of its 29 rules has been checked by the maintainer, and it is not validated.
- It checks reporting and internal consistency. It does not verify data against databases, recalculate the inventory or impacts, or check ISO conformity. The rescaling above is arithmetic on your reported values only.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.

## Draft AI-use statement

Adapt this to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
