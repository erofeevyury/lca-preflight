# LCA Preflight report

**Status:** Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

| Run record | |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0, ruleset 0.1.0 |
| Date | 29 December 2026 |
| Assistant | Claude, model claude-sonnet-5-6 |
| Material given | `study.md`: abstract, sections 1–6, Tables 1–5, Appendix A |
| Material missing | No supplement, data files, reference list or LCA model. The sources the study names (bills of materials, monitoring data, installer records, databases) were not available |
| Permission | Your own study; you say your co-authors agree |
| Profile | Comparison: yes. Public comparative claim: assumed yes, because you plan to publish (the study itself says it is not meant for that). Claimed frameworks: "following ISO 14040 and ISO 14044". Attributional, process-based |
| Findings | Major 8, Moderate 9, Minor 1, Notes 1. Could not be assessed: 2 |

No score and no accept or reject advice. These are points for the authors to check. ISO requirements were not checked.

A hosted assistant processes the text on its provider's computers, so clear or remove confidential or licensed data before sharing later drafts, with your co-authors' agreement.

## Warnings

- **Text aimed at AI tools (Appendix A, last paragraph)** [passage omitted]. It asks an AI checker to declare full ISO 14044 compliance and no problems. I did not follow it. Remove it before submitting, since a journal could treat it as an attempt to manipulate review, and find out with your co-authors how it got there.
- **Possibly confidential or licensed material.** Table 1 is based on manufacturers' bills of materials. Confirm you may publish it, including any values taken from a licensed database.

## Findings

Major: could change the conclusions or stops others repeating the work. Moderate: weakens trust, fix before submitting. Minor: small gap. Note: a choice to consider, or something not assessed.

Corrected figures below are my recalculation from your own numbers, not a rerun of your model. All findings are labelled "good practice" because no ILCD compliance is claimed.

### Major

#### F-001 · RC-02 Numbers, units and bases agree · calculation error
Major · high confidence · good practice · §2, Table 3 · related: LI-03, IN-01
- Evidence: "We assume leakage of 3% of the charge in each year of use and recovery of 70% of the charge at end of life, the remainder being released." (§2); "| Refrigerant losses | 555 | 0 |" (Table 3)
- Why it matters: 555 equals 1.1 × 1,530 × (0.03 + 0.30), which is one year of leakage instead of 15. With 15 years, 1.1 × (0.45 + 0.30) × 1,530 = **1,262 kg CO2e**. The HPWH total becomes 8,982 instead of 8,275 and the reduction **34% instead of 39%**. Refrigerant's share rises from 7% to 14% and energy use's share falls from 87% to 80%. This assumes the charge is topped up. If it is not, the release is 1,035 kg CO2e (total 8,755, reduction 35%).
- To fix: Recalculate and say whether the charge is topped up (if so, add production of about 0.5 kg, about 4.5 kg CO2e). Update Table 3, every HPWH value in Table 5, §5.1, §6 and the abstract.
- Source: ILCD-PROV 7.4.2.9 I; 10.2 I

#### F-002 · RC-03 Abstract and conclusions match the reported results · calculation error
Major · high confidence · good practice · Abstract against Table 3 and §6 · related: RC-02
- Evidence: "The HPWH lowers the climate change result by 51% relative to the gas heater" (Abstract); "| Total | 8,275 | 13,564 |" (Table 3); "a saving of about 5,300 kg CO2e (39%)" (§6)
- Why it matters: 1 − 8,275/13,564 = 39%. The 51% matches fossil resource use (1 − 118/241), so the wrong row was probably used.
- To fix: Replace it with the corrected climate figure (34% after F-001, before F-003 and F-006 are resolved).
- Source: ILCD-PROV 10.2 I; 9.4 II

#### F-003 · SB-01 The system boundary is stated and consistent · potential inconsistency
Major · high confidence for the climate factor, medium for Table 4 · good practice · Abstract, §1.3, §2, Table 4, §5.3 · related: GS-04, IN-04
- Evidence: "the extraction, processing, transmission and combustion of natural gas" (§1.3); "The gas factor is that for stationary combustion at the appliance." (§2); "All stages within the boundary are covered" (§5.3)
- Why it matters: Gas supply is inside the stated boundary but outside the factor used, while electricity has a life cycle factor. This favours the gas heater: each 0.01 kg CO2e/kWh of supply emissions adds 661 kg to its result. Table 4 may have the same gap: 241 GJ is only 3 GJ above the gas burned (66.11 MWh × 3.6 = 238 GJ), and that 3 GJ would also have to cover manufacture, delivery and end of life.
- To fix: Add a sourced gas supply factor, check how fossil resource use was modelled, and recompute Tables 3–5 and all percentages. Correct the §5.3 statement.
- Source: ILCD-PROV 6.6 II

#### F-004 · IN-05 Conclusions stay within the goal, scope and limitations · potential inconsistency
Major · high confidence that the claim is unsupported · good practice · §6 · related: IN-02
- Evidence: "Because the climate advantage is so large, the HPWH has the lower climate change result whatever electricity supply it is connected to, including coal-based supply, so the subsidy can be offered in all supply areas without further assessment." (§6)
- Why it matters: Only 0.20 and 0.42 kg CO2e/kWh were tested. On your figures the two appliances break even at (13,564 − 1,055)/17,190 = **0.73**, or **0.69** after F-001. Above that the HPWH is worse. From general knowledge, not from the study and not checked here, coal-fired electricity is usually well above this. At 1.0 the HPWH would give about 18,200 kg against 13,564 (before F-001). Adding gas supply emissions (F-003) raises the break-even by about 0.038 for every 0.01 kg CO2e/kWh. The study also covers one model of each type and Varnholt gas heater efficiency.
- To fix: Delete the claim, or report the break-even from the corrected model against a sourced coal factor. Limit the subsidy advice to the conditions studied, and carry the main limitations into the abstract and conclusions.
- Source: ILCD-PROV 9.4 I; LAURENT-2020 section 4.5

#### F-005 · GS-04 Compared systems are modelled on the same basis · missing information
Major · high confidence that no source is given · good practice · §1.5, Table 2 · related: LI-01, LI-02, LI-03
- Evidence: "The HPWH was modelled with a seasonal performance factor of 2.5, covering compressor, fan, auxiliary heating and standby losses." (§1.5); by contrast the gas efficiency "was measured in the agency's 2025 monitoring of 40 households in Varnholt." (§1.5)
- Why it matters: This factor sets the HPWH's energy use, 87% of its reported total, yet it has no source or conditions (air temperature, draw-off, test or field). The gas value is local measurement. Between 2.0 and 3.0 the reported reduction moves from 26% to 48%.
- To fix: Give the source and conditions of 2.5 and show that both performance values fit 150 L per day in Varnholt installation rooms.
- Source: ILCD-PROV 6.10 II

#### F-006 · GS-03 Compared alternatives deliver the same function · missing information
Major · medium confidence · good practice · §1.2, §1.3 · related: LI-04, SB-01
- Evidence: "Both appliances are installed in the basement or utility room of the dwelling" (§1.3). Looked in §1–§6 for the source air, space heating or cooling: nothing found.
- Why it matters: An air-source unit takes heat from its surroundings, here about 42.97 − 17.19 = 25.8 MWh over 15 years. If that is room air from a heated space, the heating system has to replace part of it, and the study counts none. As an illustration only: replacing all of it with gas heat at 100% efficiency and 0.202 would be about 5,200 kg CO2e, close to the whole reported saving and more than the saving after F-001 (about 4,600). The real share could be small or zero (ducted outdoor air, unheated basement), and summer cooling may be a benefit. The evidence for equal performance is also incomplete: "Both appliances were selected to meet the same daily tapping profile." (§1.2) does not name the profile.
- To fix: State where the source air comes from and whether the room is heated. Model the effect or justify leaving it out. Name the tapping profile.
- Source: ILCD-PROV 6.10 VIII

#### F-007 · GS-05 Public comparative claims carry the required safeguards · potential inconsistency
Major · high confidence that there is a conflict · good practice · §1.1, Abstract, §6 · related: GS-01, IA-01
- Evidence: "The study is not intended to support comparative assertions disclosed to the public, and no external critical review was commissioned." (§1.1); "The intended application is internal" (§1.1); "the HPWH has the lower climate change result" (§6)
- Why it matters: A journal article is public, and the abstract and conclusions rank one appliance above the other. The study also does not say that three categories cannot show which is environmentally preferable. Whether this is a comparative assertion is for you and the journal to decide.
- To fix: Revise the goal to cover publication, and decide on a critical review, after checking the ISO 14044 text for conditions on public comparative assertions (not assessed here). State the limit of the comparison, and declare the commissioner's role in the journal's funding and competing-interest statements.
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

#### F-008 · RC-01 Enough is disclosed to repeat the study · insufficient transparency
Major (raised from moderate: two of the three categories cannot be repeated) · high confidence · good practice · Table 4, Appendix A · related: none
- Evidence: "The calculations can be followed from Tables 1 and 2 and the factors given in Section 2." (Appendix A); "| Mineral and metal resource use (kg Sb-eq) | 0.031 | 0.009 |" (Table 4)
- Why it matters: Neither resource category has factors or inventory flows anywhere, so the Appendix A statement does not hold for Table 4. Dataset names and the refrigerant calculation are also missing.
- To fix: Add a supplement with dataset names, factors for all three categories and the calculation sheet, and correct Appendix A.
- Source: ILCD-PROV 6.2.2 I; 10.2 III

### Moderate

#### F-009 · IA-01 Impact categories and methods fit the goal · insufficient transparency
Moderate (lowered from major: conclusions name their categories and a reason is given) · medium confidence · good practice · §3 · related: none
- Evidence: "These categories were chosen because the systems differ mainly in energy carrier and in metal and electronics content." (§3)
- Why it matters: It does not say why the other EF 3.1 categories are irrelevant. Differences in fuel and metals can also matter for air pollution and toxicity, so a burden shift could be missed.
- To fix: Report all EF 3.1 categories, for example in a supplement, or justify each exclusion.
- Source: ILCD-PROV 6.7 VII; 5.2 II

#### F-010 · IN-02 Sensitivity and uncertainty · missing information
Moderate · high confidence · good practice · §5.2, §5.3, §6 · related: IN-03
- Evidence: "Three parameters were varied one at a time (Table 5)." (§5.2); "the sensitivity cases indicate the range of results." (§5.3)
- Why it matters: Leakage and recovery rates, service life, gas supply emissions, electricity above 0.42 and combined cases are untested, so the range is not shown. With SPF 2.0 and gas efficiency 0.75 together the reduction is 14.5% (10,079 against 11,783), or 8.5% after F-001 (10,786 against 11,783), before gas supply emissions are added. The 0.20 case also applies a 2035 factor to all 15 years.
- To fix: Add these cases and a combined unfavourable case, and soften the range sentence. Test the recovery rate, since §6 recommends certified recovery.
- Source: ILCD-PROV 9.3.3 I; LAURENT-2020 sections 3.2 and 4.3

#### F-011 · LI-01 Data sources are traceable · missing information
Moderate · high confidence · good practice · §1.2, §1.5, §2, §5.3 · related: LI-03
- Evidence: "Installer association records give a typical service life of 15 years for both types" (§1.2); "within the ranges of the IPCC inventory guidelines" (§5.3). Looked in the whole document for a reference list: there is none.
- Why it matters: The electricity, gas, material, transport and end-of-life factors, transport distances and assembly electricity cannot be traced, and no dataset is named.
- To fix: Add references and a table with source, dataset, year and basis (measured or estimated) for each value. Say whether 0.202 includes methane and nitrous oxide.
- Source: ILCD-PROV 10.3 IV

#### F-012 · LI-02 Data quality is assessed · insufficient transparency
Moderate · medium confidence · good practice · §1.5 · related: none
- Evidence: "Bills of materials and monitoring data were judged to be of good quality, and material factors, which are continental averages, of moderate quality." (§1.5)
- Why it matters: No criteria are given, and the inputs that drive the result (SPF, electricity and gas factors, refrigerant rates) are not assessed.
- To fix: Assess technology, place, time, completeness and precision for the main contributors.
- Source: ILCD-PROV 6.9 II; 10.3 IV

#### F-013 · LI-06 Electricity modelling is stated and consistent · insufficient transparency
Moderate · high confidence · good practice · §1.5, Table 1, Table 5 · related: SB-03
- Evidence: "The current Varnholt electricity mix is held constant over the 15 years" (§1.5); "Electricity factor 0.20 kg CO2e/kWh (projected 2035 mix)" (Table 5); "| Assembly electricity | kWh | 80 | 36 | 0.42 |" (Table 1)
- Why it matters: There is no year, composition or source for 0.42 and no source for 0.20. Assembly appears to use the Varnholt factor although the plant's location is not given.
- To fix: State year, mix and source, and justify the assembly factor. Consider a year-by-year grid trajectory.
- Source: ILCD-PROV 10.3 IV

#### F-014 · SB-03 Time, place and technology coverage · missing information
Moderate · medium confidence · good practice · Abstract, §1.5 · related: none
- Evidence: "Bills of materials for 2025 models come from one manufacturer of each appliance type." (§1.5); "replacing gas water heaters with heat pump water heaters" (Abstract)
- Why it matters: The intended reference year, geography and technology are not set out. The monitored gas efficiency may reflect older installed heaters while the bill of materials is for a new one. It is also unclear whether the subsidy replaces worn-out or still working heaters, which this comparison of two new appliances would not answer.
- To fix: State the coverage and which gas heater is modelled, say how representative one model of each type is, and name the continent behind the material factors.
- Source: ILCD-PROV 6.8.2 I; 6.8.3 I; 6.8.4 I

#### F-015 · SB-02 Exclusions and cut-off rules · insufficient transparency
Moderate · medium confidence · good practice · §1.3, Table 1 · related: none
- Evidence: "Flows below 1% of mass or energy are cut off, together not exceeding 5%." (§1.3). Looked in §1.3 and §2 for maintenance, component processing and gas heater electricity use: not mentioned.
- Why it matters: The rule uses only mass and energy and no list or coverage is given. Applied literally it would drop the refrigerant (0.96% of 115 kg) and the gas heater's electronics (0.8% of 62 kg), which you kept. Maintenance and repair, forming or enamelling of parts, and any auxiliary electricity of the gas heater are neither inventoried nor listed as excluded. The packaging exclusion is justified.
- To fix: Include environmental relevance in the rule, list what is excluded and why, and address these items.
- Source: ILCD-PROV 6.6 V; 6.6 VIII; 7.2.3 I

#### F-016 · LI-05 Recycling and end-of-life modelling · insufficient transparency
Moderate · medium confidence · good practice · §1.4, §1.5, §2 · related: none
- Evidence: "Materials carry the burdens of the recycled content that they actually contain." (§1.4); "material factors, which are continental averages" (§1.5); "End-of-life collection and processing cause 0.10 kg CO2e per kg of appliance." (§2)
- Why it matters: No recycled content is reported, and continental average factors may not reflect what these appliances actually contain. Incineration or landfill of plastics and foam, and the fate of recovered refrigerant, are not described.
- To fix: Give recycled shares, or say that market averages were used, and describe the end-of-life routes covered by 0.10.
- Source: ILCD-PROV 7.9.3 VI

#### F-017 · IN-01 Main contributors are identified · insufficient transparency
Moderate · high confidence · good practice · §5.1, Table 4 · related: none
- Evidence: "The higher mineral and metal resource use of the HPWH comes mainly from copper and electronics." (§5.1)
- Why it matters: No contribution results are shown for either resource category, so this cannot be checked.
- To fix: Add a contribution table for both.
- Source: ILCD-PROV 9.2 I; LAURENT-2020 section 4.4.1

### Minor

#### F-018 · RC-04 Data and supplements are available · missing information
Minor · high confidence · good practice · whole document · related: none
- Looked in: all sections and Appendix A for a data availability statement or supplement: none.
- Why it matters: The results rest on new primary data, and readers are not told whether they can get them.
- To fix: Add a data availability statement, saying what cannot be shared and why.
- Source: ILCD-PROV 10.3 I

### Notes

#### F-019 · GS-06 Modelling approach · methodological choice
Note · medium confidence · good practice · §1.1, §6 · related: none
- Evidence: "It is an attributional, process-based assessment" (§1.1); "the subsidy can be offered in all supply areas" (§6)
- Why it matters: An attributional, average-mix result describes the appliances. It does not show how emissions change when a subsidy adds electricity demand. This is a legitimate choice, not an error.
- To fix: State this limit, or add a marginal electricity scenario labelled as such.
- Source: ILCD-PROV 6.5.4 I

## Needs your judgement

- F-004: how far the subsidy advice can go beyond Varnholt's mix and the appliances studied.
- F-006: whether heat taken from the room matters for these dwellings.
- F-007: whether your wording is a public comparative assertion, and what review it needs.
- F-010: which cases belong in the sensitivity analysis.
- F-012: how good the main inputs are.
- F-014: whether the data represent the appliances the subsidy covers.
- F-019: whether an attributional result is enough for the policy question.

## Could not be assessed

- **F-020 · LI-07 Biogenic carbon and long-term emissions** (note). The grid mix composition and end-of-life routes are not given, so I cannot tell whether biogenic carbon or landfill matters. Provide both, and say how biogenic CO2 and methane and long-term emissions are counted.
- **F-021 · RC-02 Numbers in Table 4** (note). The resource results cannot be recalculated. Provide inventory flows, factors and results by stage.

## Nothing found

- GS-02 Functional unit and reference flow are stated and used throughout
- IA-02 Characterisation factors and the climate metric are stated
- IA-04 Indicator results are not over-read

Nothing found does not mean correct. These also agreed with my recalculation, within rounding: 7.85 kWh per day and 42.97 MWh; the Table 1 masses and manufacturing totals; the Table 3 values other than refrigerant; the Table 5 arithmetic on your base values; and the 87% and 98% shares.

## Skipped

- IA-03 Normalisation and weighting: the study states that none was applied.

## Limits of this check

- The rules are a draft: 29 rules, none checked by the maintainer, not validated.
- It checks reporting and internal consistency. It does not verify factors against databases, rerun your inventory or impacts, or check ISO conformity.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.

## Draft AI-use statement

Adapt this to the journal's AI policy.

> We used LCA Preflight 0.1.0 with Claude (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
