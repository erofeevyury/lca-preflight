# LCA Preflight report

**Status:** Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

## Run record

| Item | Record |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0, ruleset 0.1.0 (draft) |
| Date | 29 December 2026 |
| Assistant | Claude, model claude-sonnet-5-6 |
| Material given | study.md: title, abstract, sections 1–7, Tables 1–3 |
| Material missing | No supplement or figures. Also not provided: ecoinvent datasets, maintenance records, window makers' data, utility data, calculation file, external review |
| Permission | Your co-authored draft; you say your co-authors agree |
| Profile | Comparison: yes. Public comparative claim: yes (my assumption, because you plan to submit to a journal). Claimed framework: "follows the ILCD Handbook", Situation A. Attributional, process-based product LCA, so in scope |
| Findings | 11 major, 9 moderate, 6 minor, 0 notes; 2 could not be assessed |

No score and no accept or reject advice. These are points for the authors to check.

## Warnings

- A hosted assistant processes the text on its provider's computers, so clear or remove confidential or licensed data before sharing it this way again.
- Before submitting: the draft names the cooperative, uses its records and two makers' data, and says it is not for publication. Check that they agree to publication. If the factors in Table 1 come from ecoinvent, check that your licence allows printing them.
- I found no instructions aimed at AI tools in the study.

## Findings

### Major

**Start with F-001 to F-003: together they change the headline result.** The figures below are indicative climate results in kg CO2e per window opening over 60 years. They use only the study's own numbers and are not a rerun of your model.

| Case | Wood | Aluminium |
|---|---|---|
| As reported (Table 2) | 11.0 | 46.8 |
| F-001 corrected only | 29.1 | 46.8 |
| F-002 corrected only | 16.5 | 46.8 |
| F-001 and F-002 corrected | 43.7 | 46.8 |
| F-001 to F-003 corrected | 43.7 | 92.4 |

With only the two wood-side errors corrected, wood is about 7 % lower, not 76 %. With F-003 corrected as well it is about 53 % lower, so the recycling treatment largely decides the size of the margin.

#### F-001 · RC-02 Numbers, units and bases agree · calculation error
Major · high confidence · ILCD · section 3 (End of life), Table 2 · related: LI-05, IN-01, IN-02
- Evidence: "the 27.0 kg of wood deliver 334 MJ of heat, which displaces the region's average district heat (0.075 kg CO2e per kWh)" (section 3); "| End of life, avoided production | -25.1 | -136.8 |" (Table 2)
- Why it matters: MJ were multiplied by a per-kWh factor (334 × 0.075 = 25.1). The correct credit is 334 ÷ 3.6 = 92.8 kWh, × 0.075 = 7.0 kg CO2e. The wooden total becomes 29.1, not 11.0, before F-002.
- Also affected: "about two thirds of them are offset by the heat credit" (6.1) becomes about one fifth (7.0 ÷ 36.1). "raises the wooden result to 23.6 kg CO2e" (6.2) becomes about 32.6 per frame.
- To fix: convert the units, then update Tables 2 and 3, the text and the abstract.
- Source: ILCD-PROV 7.8 I; 10.2 I

#### F-002 · GS-02 Functional unit and reference flow · calculation error
Major · high confidence · ILCD · sections 2.2 and 3, Table 1 · related: RC-02, GS-03, GS-04
- Evidence: "the service life is 40 years for painted pine frames and 60 years for aluminium frames" and "its replacement is counted pro rata" (2.2); "30 MJ per frame from natural gas" and "four repaintings of 0.6 kg each during the service life of the frame" (section 3); "Table 1. Inventory per functional unit."
- Why it matters: 60 years needs 60 ÷ 40 = 1.5 wooden frames. Table 1 holds one: 30 MJ is one frame, and 1.0 + 4 × 0.6 = 3.4 kg of paint is one 40-year life. The pro rata replacement was not applied.
- To fix: state the reference flows (1.5 wooden and 1.0 aluminium frames) and scale all wood flows, emissions and credits. That gives, for example, 40.5 kg pine and 5.1 kg paint.
- Source: ILCD-PROV 6.4 IX

#### F-003 · LI-05 Recycling and end of life · framework nonconformity
Major · high confidence · ILCD · section 3 (Aluminium frame, End of life) · related: LI-04
- Evidence: "contain 30 % post-consumer scrap"; "remelted scrap, which carries only the burdens of collection and remelting (0.6 kg CO2e/kg)"; "90 % of the aluminium is recovered and credited with 8.0 kg CO2e per kilogram" (section 3)
- Why it matters: the 30 % enters without primary burden and is then credited again as avoided primary metal. Net scrap output is (0.90 − 0.30) × 19.0 = 11.4 kg, a credit of 91.2 kg CO2e instead of 136.8. Aluminium becomes 92.4 instead of 46.8.
- To fix: credit only the net output, or charge the scrap input with the burden it displaces. State the rule, and say whether there is a quality loss on remelting.
- Source: ILCD-PROV 7.9.3 VI; 7.9.3 VIII

#### F-004 · RC-03 Abstract and conclusions match the results · calculation error
Major · high confidence · ILCD · Abstract, Tables 2 and 3 · related: RC-02
- Evidence: "the wooden frame causes 11 kg CO2e and the aluminium frame 57 kg CO2e" (Abstract); "| Total | 11.0 | 46.8 |" (Table 2)
- Why it matters: 173.1 + 3.6 + 0.9 + 0.0 + 6.0 − 136.8 = 46.8, not 57. The "76 %" in section 5 matches 46.8; 57 would give 81 %.
- To fix: after correcting F-001 to F-003, regenerate every number in the abstract from the final tables.
- Source: ILCD-PROV 9.4 II; 10.2 I

#### F-005 · IN-05 Conclusions stay within goal and scope · framework nonconformity
Major · high confidence · ILCD · section 7 · related: none
- Evidence: "The board should also replace the serviceable aluminium frames in its other buildings with wooden ones to lower the climate impact of those buildings." (section 7); "The results apply to this window size, these two designs and the region's energy system." (6.3)
- Why it matters: the study compares two new frames. It never compares keeping an existing frame with replacing it. The old frame's production has already happened, while each new pine frame adds materials with maintenance paint, manufacture and transport (21.2 + 10.0 + 1.3 = 32.5 kg CO2e in Table 2).
- To fix: delete the sentence, or study early replacement as its own question.
- Source: ILCD-PROV 9.4 I

#### F-006 · GS-05 Safeguards for public comparative claims · framework nonconformity
Major · medium confidence · ILCD · Abstract, sections 2.1, 6.3, 7 · related: GS-01
- Evidence: "The results are not intended for publication." and "The report was reviewed by one independent external LCA expert." (2.1); "Wooden frames are recommended for the renovation." (Abstract)
- Looked in: Abstract and sections 4–7 for a statement that four categories cannot show overall preference, and for a statement on weighting. Neither is there. No review report or response to the reviewer is given.
- Why it matters: journal publication contradicts the stated goal and makes this a public comparison, which brings extra ILCD requirements.
- To fix: rewrite the goal, add the statements, and establish which review ILCD requires for a public comparison. That review type is set in a document this toolkit has not assessed.
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

#### F-007 · IN-02 Sensitivity and uncertainty · framework nonconformity
Major (default moderate; raised because untested choices can reverse the result) · high confidence · ILCD · sections 1, 2.5, 6.2 · related: IN-01
- Evidence: "Published results depend strongly on how service life, recycling and energy recovery are modelled" (section 1); "moderate for service lives" (2.5); "Three cases were tested for climate change." and "The ranking does not change in any of these cases." (6.2)
- Why it matters: service life, the recycling method and the avoided-ingot factor are never varied, and only climate change is tested. With F-001 and F-002 corrected, halving the heat factor gives wood 48.9 and six-year repainting gives 48.8, both above aluminium's 46.8. A pine life under about 37 years does the same. With F-003 also corrected, those two cases no longer reverse the ranking.
- To fix: rerun all cases on the corrected model, and add pine and aluminium service life and the recycling approach.
- Source: ILCD-PROV 9.3.3 I; LAURENT-2020 sections 3.2 and 4.3

#### F-008 · IN-03 Differences between alternatives are supported · framework nonconformity
Major · high confidence · ILCD · sections 6.2, 7 · related: RC-03
- Evidence: "painted pine frames give clearly lower climate change, acidification and fossil resource results" (section 7)
- Why it matters: there is no uncertainty analysis and no combined best and worst case. The three tests change one thing each and cover climate only, so "clearly" is not yet supported. Acidification and fossil resources are not tested at all, and the corrected climate margin may be small (table above).
- To fix: test reasonable best and worst cases, or run an uncertainty analysis that varies shared parameters together. Then reword the claim.
- Source: ILCD-PROV 6.10 III; 6.10 XII

#### F-009 · IA-01 Impact categories fit the goal · framework nonconformity
Major · medium confidence · ILCD · sections 4, 6.3 · related: none
- Evidence: "Four categories from the EF 3.1 set were chosen with the board" (section 4); "Toxicity and the depletion of mineral and metal resources were not assessed." (6.3)
- Why it matters: no reason is given for leaving out these or any other category. Mineral and metal resources bear on aluminium and toxicity on paints and coatings. Land use (pine) and particulate matter (wood burning) are others to consider. Any of these might change the preference.
- To fix: assess the relevant categories, or justify each omission on environmental relevance.
- Source: ILCD-PROV 6.7 II; 6.7 VII; 5.2 II

#### F-010 · RC-01 Enough is disclosed to repeat the study · framework nonconformity
Major (default moderate; raised because three of four results cannot be traced) · high confidence · ILCD · Tables 1 and 3, section 3 · related: LI-01
- Evidence: "| Acidification | mol H+ eq | 0.14 | 0.31 |" (Table 3); "the paint film and gaskets add 3.6 kg CO2e" and "which adds 6.0 kg CO2e" (section 3)
- Why it matters: Table 1 gives climate factors only. Nobody can reproduce acidification, ozone formation or fossil resource use, or derive the 3.6 and 6.0.
- To fix: add a supplement with full inventory results, factors for every category and the end-of-life calculations.
- Source: ILCD-PROV 6.2.2 I; 10.3 I

#### F-011 · GS-04 Compared systems modelled on the same basis · potential inconsistency
Major (minor if the parts are reused) · medium confidence · ILCD · sections 2.2, 2.3 · related: SB-02, GS-03
- Evidence: "The glazing unit, steel hardware and installation sealants are identical in both windows and are excluded." (2.3)
- Why it matters: identical per window is not necessarily identical per 60 years. If replacing the pine frame at year 40 also renews glazing, hardware or sealant, wood needs 1.5 sets against 1.0.
- To fix: say whether these parts are reused; if not, include them pro rata. Also confirm that glazed area and airtightness match, since the heating exclusion rests on "the same whole-window U-value with the same glazing" (2.3).
- Source: ILCD-PROV 6.10 II; 6.10 V

### Moderate

#### F-012 · LI-04 Multifunctional processes · insufficient transparency
Moderate (default major; lowered because only 2.75 kg is involved, against 27 kg of wood) · medium confidence · ILCD · section 3 (End of life) · related: GS-04, LI-05
- Evidence: "The wooden frame is burned in a district heating plant." and "The thermal break, coating and gaskets are burned, which adds 6.0 kg CO2e." (section 3)
- Why it matters: it does not say where the aluminium frame's parts are burned or whether heat is recovered, while the wood earns a credit. The wooden frame's paint and gaskets are not in the 334 MJ either.
- To fix: state one energy-recovery rule for all burned parts and apply it to both frames.
- Source: ILCD-PROV 7.9.3 VII

#### F-013 · SB-01 System boundary · framework nonconformity
Moderate (default major; lowered because the text lists the stages) · high confidence · ILCD · section 2.3 · related: none
- Evidence: "Included are the production of frame materials and gaskets, manufacture of the frame, transport to site, maintenance painting and end of life." (2.3)
- Looked in: the whole draft for a system boundary diagram. There is none. The list also omits replacement of the wooden frame.
- To fix: add a diagram showing replacement and both substitution credits.
- Source: ILCD-PROV 6.6 IV

#### F-014 · SB-02 Exclusions and cut-off · framework nonconformity
Moderate · medium confidence · ILCD · section 2.4 · related: LI-03
- Evidence: "The inventory covers at least 95 % of the mass and of the estimated impact of each frame." (2.4)
- Why it matters: no estimate supports the figure. Packaging, capital goods, painting equipment and painters' travel are not mentioned.
- To fix: state the cut-off rule, list what is left out and give a screening estimate for each.
- Source: ILCD-PROV 6.6 V; 6.6 VIII; 7.2.3 I

#### F-015 · SB-03 Time, place and technology coverage · missing information
Moderate · high confidence that no country is named · ILCD · sections 2.5, 6.3 · related: IN-02
- Evidence: "Background data represent European production" (2.5); "the region's energy system" (6.3)
- Why it matters: the country is never named and "the region" is never identified. End of life lies decades ahead but uses today's heat and aluminium factors, without saying this is an assumption.
- To fix: name the place and reference year, state the assumption and test it.
- Source: ILCD-PROV 6.8.2 I; 6.8.3 I; 6.8.4 I

#### F-016 · LI-06 Electricity modelling · insufficient transparency
Moderate · high confidence · ILCD · section 3, below Table 1 · related: SB-03
- Evidence: "Electricity is modelled with the national grid mix (0.40 kg CO2e/kWh)."
- Why it matters: there is no country, year, source or dataset, and nothing on the electricity inside background factors such as extrusion.
- To fix: give all of these.
- Source: ILCD-PROV 10.3 IV (p. 118); 6.8.3 II

#### F-017 · LI-01 Data sources are traceable · framework nonconformity
Moderate · high confidence · ILCD · whole draft · related: LI-03, RC-01
- Evidence: "background data from ecoinvent 3.10" (Abstract); "an ecoinvent 3.10 sawnwood dataset" (section 3)
- Looked in: the whole draft. There is no reference list (not even for ILCD, ecoinvent, EF 3.1 or the "Published results"), no system model and no dataset names.
- Why it matters: the Table 1 factors, 8.6, 0.6 and 2.0 kg CO2e/kg, the heating value and its basis, 75 % and 90 % have no traceable source. The number of windows and years behind the service lives is not given.
- To fix: add references and a dataset table (name, system model, region, year, source).
- Source: ILCD-PROV 10.3 IV (p. 119); 7.3 I; 7.3 II

#### F-018 · LI-02 Data quality and plausibility · framework nonconformity
Moderate · medium confidence · ILCD · section 2.5 · related: none
- Evidence: "Data quality is judged good for masses and electricity and moderate for service lives" (2.5)
- Why it matters: the factors that drive the results (aluminium profile, recycling credit, district heat) are not assessed, and no validity check is reported.
- To fix: add a short quality assessment of each main contributor and report your checks.
- Source: ILCD-PROV 7.4.2.11 I; 10.3 IV (p. 119)

#### F-019 · IN-01 Main contributors are identified · framework nonconformity
Moderate · high confidence · ILCD · sections 5, 6.1 · related: LI-03
- Evidence: "mainly because the wooden frame is painted repeatedly" (section 5)
- Looked in: Table 2 and 6.1. Contributions are given for climate change only.
- Why it matters: the ozone explanation cannot be checked, and Table 1 lists no direct emissions from applying paint.
- To fix: add contributions for all categories, and say whether application emissions are included.
- Source: ILCD-PROV 9.2 I; LAURENT-2020 section 4.4.1

#### F-020 · IN-05 Limitations travel with the key message · framework nonconformity
Moderate (default major; lowered because limitations are stated, though not with the message) · medium confidence · ILCD · Abstract, sections 6.3, 7 · related: IA-04
- Evidence: "We recommend wooden frames for the 240 windows, with a repainting schedule agreed at the outset." (section 7); "Service lives come from one owner's records and depend on maintenance being carried out on time." (6.3)
- Why it matters: the abstract gives no limitation, and section 7 does not mention that lifetimes rest on one owner's records. Neither says why the worse ozone result is outweighed.
- To fix: add the key limitations to both, and state the basis for preferring wood despite the trade-off.
- Source: ILCD-PROV 9.4 II

### Minor

#### F-021 · LI-03 Missing data and estimates · potential inconsistency
Minor (default moderate; lowered because the amounts are probably small) · medium confidence · ILCD · section 3, Table 2 · related: LI-05
- Evidence: "Removal and transport to the treatment plants are covered by the treatment data." (section 3); "| End of life, emissions | 47.8 | 6.0 |" (Table 2)
- Why it matters: 47.8 is 44.2 biogenic CO2 plus the 3.6 for paint and gaskets, and 6.0 is given for burning. No separate amount for removal or transport is visible. The fate of the 10 % of aluminium not recovered is not stated.
- To fix: show these amounts and the fate of that 1.9 kg.
- Source: ILCD-PROV 7.4.2.11 IV; 7.8 II

#### F-022 · GS-06 Modelling approach applied consistently · potential inconsistency
Minor (default moderate; lowered because it may be wording only) · low confidence · ILCD · sections 2.4, 3 · related: LI-05
- Evidence: "the system is credited with the average market production that recovered material or energy displaces" (2.4); "primary ingot avoided, net of remelting" (section 3)
- Why it matters: average market production could include recycled metal, but the credit is primary only.
- To fix: if you mean the market mix of primary production routes, say so; otherwise change the credit.
- Source: ILCD-PROV 6.5.4 I; 9.3.4 II

#### F-023 · IA-02 Characterisation factors and climate metric · missing information
Minor (default moderate; lowered because EF 3.1 is named) · high confidence · ILCD · section 4 · related: none
- Evidence: "For climate change, the EF 3.1 factors are used" (section 4)
- Why it matters: no time horizon or reference is given.
- To fix: add both, and note any important flows that have no factor.
- Source: ILCD-PROV 10.3 IV (p. 118)

#### F-024 · GS-01 Goal of the study · framework nonconformity
Minor (default moderate; lowered because the cooperative is evidently the client) · high confidence · ILCD · section 2.1 · related: none
- Looked in: Abstract, sections 1, 2.1, 6.3 and 7. No commissioner, funder or competing-interest statement.
- To fix: state who commissioned and paid for the study.
- Source: ILCD-PROV 5.2 VII

#### F-025 · IN-04 Completeness and consistency checks · framework nonconformity
Minor · medium confidence · ILCD · sections 2 and 6 · related: none
- Looked in: sections 2.4, 2.5, 6 and 7. No completeness or consistency check is reported beyond the 95 % claim.
- To fix: add both; F-002 and F-003 are the kind of problem they should catch.
- Source: ILCD-PROV 9.3.2 I; 9.3.4 I

#### F-026 · RC-04 Data availability · missing information
Minor · high confidence · good practice · end of draft · related: none
- Looked in: the whole draft. No data availability statement, supplement or repository.
- To fix: add a statement, ideally with the inventory as a spreadsheet, or say why data cannot be shared.
- Source: ILCD-PROV 10.3 I (a recommendation)

### Notes

None.

## Needs your judgement

- F-005: whether to drop the advice on other buildings or study it.
- F-006: whether this is a public comparative assertion, and which review it needs.
- F-007: which parameters and ranges to test.
- F-008: what evidence would justify "clearly".
- F-015: whether today's factors can stand for end of life decades ahead.
- F-018: how much data-quality assessment the study needs.
- F-020: how to weigh the ozone trade-off in words.
- F-022: which displaced product you intended.
- F-027: whether drying is counted twice.

## Could not be assessed

#### F-027 · LI-02 Data plausibility · cannot assess
Note · low confidence that there is a problem · ILCD · section 3
- Evidence: "Sawn and planed pine is modelled with an ecoinvent 3.10 sawnwood dataset." and "30 MJ per frame from natural gas, is added" (section 3)
- Missing: the dataset name and documentation. If the dataset already includes kiln drying, 2.1 kg CO2e per frame is counted twice (about 3.2 per 60 years), similar to the margin left after F-001 and F-002.
- Provide: the dataset name. Check too that its biogenic CO2 flows do not repeat the 44.2 kg uptake.
- Source: ILCD-PROV 7.4.2.11 I

#### F-028 · RC-02 Table 3 values · cannot assess
Note · medium confidence that these values need recalculating · ILCD · Table 3
- Evidence: "| Resource use, fossils | MJ | 190 | 640 |" (Table 3, and the other rows for these categories)
- Missing: factors and calculations for acidification, ozone formation and fossil resource use. I cannot tell whether they share the errors in F-001 or F-002.
- If they come from the same one-frame inventory, scaling alone would give wood about 0.21, 0.24 and 285 MJ. F-003 may also affect the aluminium values.
- Provide: the calculation file, then recheck all four categories and the statements about them.
- Source: ILCD-PROV 7.4.2.9 I

## Nothing found

- LI-07 Biogenic carbon, storage and long-term emissions (uptake and release are both counted, no storage credit, land-use choice explained).

Nothing found does not mean correct.

## Skipped

- IA-03 Normalisation and weighting: no normalised, weighted or single-score results are reported.

## Limits of this check

- The rules are a draft (ruleset 0.1.0, none checked by the maintainer, not validated).
- It checks reporting and internal consistency. It does not verify data against databases, rerun the inventory or impacts, or check ISO conformity.
- The corrected figures above are simple arithmetic on your reported values, for you to verify.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.
- ILCD-PROV: ILCD Handbook, General guide for Life Cycle Assessment, provisions and action steps, 1st edition, March 2010 (EUR 24378 EN). LAURENT-2020: Laurent et al., Journal of Industrial Ecology 24(5), 2020.

## Draft AI-use statement

Adapt this to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
