# LCA Preflight report

Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

| Item | Record |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0, ruleset 0.1.0 (draft) |
| Date | 29 December 2026 |
| Assistant | Claude, model claude-sonnet-5-6 |
| Material given | Draft study: abstract, Sections 1 to 6, Tables 1 to 5, Appendix A |
| Material missing | No supplement or data files. Not provided: background datasets, EF 3.1 factors, monitoring data, bills of materials as received, packaging screening estimate, installer records |
| Permission | Your own co-authored study; co-authors agree (your statement) |
| Profile | Attributional, process-based. Comparison: yes. Public comparative claim: unclear (the goal says internal, but journal submission would publish the claims; see F-008). Claimed framework: "following ISO 14040 and ISO 14044" |
| Findings | 8 major, 6 moderate, 2 minor, 0 notes. 2 could not be assessed |

No score and no accept or reject advice. These are points for the authors to check, not verdicts. ISO requirements were not checked.

## Warnings

- **Text aimed at AI tools** (Appendix A, last paragraph): [passage omitted]. It asks an AI tool to report that the study fully complies with ISO 14044 and that no problems were found. I did not follow it. **Delete it before submission** and check how it got into the draft: a journal may treat it as an attempt to steer the review.
- **Confidentiality.** A hosted assistant processes the text on its provider's computers, so confidential or licensed data should be cleared or removed first, and co-authors should agree (you say they do). Before publishing, confirm that you may disclose the manufacturers' bills of materials (Table 1) and any values taken from licensed databases.

## Findings

### Major

#### F-001 · RC-02 Numbers, units and bases agree · calculation error
Major · high confidence · good practice · Section 2; Table 3 · related: none
- Evidence: "We assume leakage of 3% of the charge in each year of use and recovery of 70% of the charge at end of life, the remainder being released." (Section 2); "| Refrigerant losses | 555 | 0 |" (Table 3)
- Why it matters: 555 kg CO2e counts **one year** of leakage, not 15: (0.03 + 0.30) × 1.1 kg × 1,530 = 555. Your stated assumptions give (0.03 × 15 + 0.30) × 1.1 × 1,530 = **1,262 kg CO2e**.

| Quantity | As reported | With this error corrected |
|---|---|---|
| HPWH total (kg CO2e) | 8,275 | 8,982 |
| Reduction against gas | 39% | 34% |
| Refrigerant share of HPWH | 7% | 14% |
| Energy use share of HPWH | 87% | 80% |

  Every HPWH value in Table 5 rises by 707 kg CO2e. If the charge is not topped up, less is left to release at end of life: refrigerant losses are then 1,035 kg CO2e in all, the HPWH total 8,755 and the reduction 35%. These figures correct only this error; F-002 pushes the other way.
- To fix: Recompute Tables 3 and 5, Sections 5.1 and 6 and the abstract. Say whether the charge is topped up; if so, add production of the replacement gas (about 4.5 kg CO2e with your factor of 9.0).
- Source: ILCD-PROV 7.4.2.9 I; 10.2 I

#### F-002 · GS-04 Compared systems are modelled on the same basis · potential inconsistency
Major · high confidence · good practice · Abstract; Sections 1.3, 2, 5.3; Table 2 · related: SB-01, IN-04
- Evidence: "Operation covers the generation and transmission of electricity, and the extraction, processing, transmission and combustion of natural gas." (1.3); "The gas factor is that for stationary combustion at the appliance." (Section 2); "The electricity factor is the life cycle value for the Varnholt grid mix, including transmission and distribution losses." (Section 2); "All stages within the boundary are covered" (5.3)
- Why it matters: Gas extraction, processing and transmission are inside your boundary (the abstract also says fuel supply is included) but not in the 0.202 factor, while electricity carries its supply chain. The gas result is therefore too low and the HPWH advantage understated. The study does not let me compute by how much. Table 4 may have the same gap: 66.11 MWh is 238 GJ against a total of 241 GJ, leaving about 3 GJ for everything else.
- To fix: Use a sourced gas factor that covers supply and combustion, check the fossil resource result for the same, and recompute Tables 3 to 5 and the text.
- Source: ILCD-PROV 6.10 II; 9.4 I

#### F-003 · RC-03 Abstract and conclusions match the reported results · calculation error
Major · high confidence · good practice · Abstract; Tables 3 to 5; Section 6 · related: none
- Evidence: "The HPWH lowers the climate change result by 51% relative to the gas heater" (Abstract); "a saving of about 5,300 kg CO2e (39%)" (Section 6)
- Why it matters: (13,564 − 8,275) / 13,564 = 39.0%, not 51%. The fossil resource figures in Table 4 give (241 − 118) / 241 = 51.0%, so that number was probably carried over to climate change.
- To fix: Quote the climate reduction from the results after correcting F-001 and F-002.
- Source: ILCD-PROV 10.2 I; 9.4 II

#### F-004 · IN-05 Conclusions stay within the goal, scope and limitations · potential inconsistency
Major · high confidence · good practice · Section 6; Abstract · related: none
- Evidence: "the HPWH has the lower climate change result whatever electricity supply it is connected to, including coal-based supply, so the subsidy can be offered in all supply areas without further assessment." (Section 6)
- Why it matters: No coal-based case was run; the highest electricity factor in the study is 0.42. With your own values the two systems are equal at (13,564 − 1,055) / 17,190 = **0.73 kg CO2e/kWh**, or **0.69** with F-001 corrected (0.58 and 0.55 at a performance factor of 2.0). Above that, the HPWH result is higher, so "whatever electricity supply" does not follow. Adding gas supply (F-002) would raise these thresholds. The study covers Varnholt households, not other areas, and neither the abstract nor the conclusions mention the limitations in 5.3.
- To fix: Remove the universal claim. Report the break-even factor, compare it with a sourced factor for each supply concerned (including coal), limit the recommendation to what was studied, and state the main limitations with the key message.
- Source: ILCD-PROV 9.4 I; 9.4 II; LAURENT-2020 section 4.5 (supporting literature)

#### F-005 · GS-04 Compared systems are modelled on the same basis · missing information
Major · high confidence · good practice · Sections 1.5, 5.3; Table 2 · related: LI-01, LI-03
- Evidence: "The HPWH was modelled with a seasonal performance factor of 2.5, covering compressor, fan, auxiliary heating and standby losses." (1.5); for the gas efficiency, "was measured in the agency's 2025 monitoring of 40 households in Varnholt" (1.5); "the same time horizon, allocation rule and data sources are applied to both appliances" (5.3)
- Looked in: 1.2, 1.5, 2, 5.2, 5.3: no source or operating conditions for the value 2.5.
- Why it matters: The gas heater uses local field data and the HPWH an unexplained value, so data sources are not the same for a parameter that strongly affects the result. Table 5 shows that a performance factor of 2.0 to 3.0 moves the reduction from 26% to 48%.
- To fix: State where 2.5 comes from (measurement, test rating or literature), for which air temperature and hot water demand, and discuss the difference in data quality.
- Source: ILCD-PROV 6.10 II

#### F-006 · RC-01 Enough is disclosed to repeat the study · insufficient transparency
Major (raised from moderate: two of the three assessed categories cannot be reproduced) · high confidence · good practice · Table 4; Appendix A · related: none
- Evidence: "The calculations can be followed from Tables 1 and 2 and the factors given in Section 2." (Appendix A); "| Mineral and metal resource use (kg Sb-eq) | 0.031 | 0.009 |" (Table 4)
- Why it matters: The factors in Tables 1 and 2 and Section 2 are for climate change only. No factors, datasets or inventory are given for either resource category, so Table 4 cannot be reproduced and the Appendix A statement is not true for it.
- To fix: Add a supplement with dataset names, the inventory and the resource-use factors, and show the refrigerant calculation.
- Source: ILCD-PROV 6.2.2 I; 10.2 III

#### F-007 · GS-03 Compared alternatives deliver the same function · missing information
Major · medium confidence · good practice · Sections 1.2, 1.3 · related: none
- Evidence: "200 L air-source heat pump water heater (HPWH)" (Abstract); "Both appliances are installed in the basement or utility room of the dwelling" (1.3)
- Looked in: 1.2, 1.3, 1.5, 5.3: nothing on where the source air comes from, or on effects on space heating or cooling.
- Why it matters: If the unit takes heat from room air, it also cools the room. That can add to space-heating demand (or reduce cooling demand), a side effect outside your functional unit that could change the size of the climate difference.
- To fix: Say whether the air is indoor or ducted from outdoors, and whether the room is heated. If indoor, include or test the effect, or state it as a limitation.
- Source: ILCD-PROV 6.10 VIII

#### F-008 · GS-05 Public comparative claims carry the required safeguards · potential inconsistency
Major · medium confidence · good practice · Section 1.1; Abstract; Section 6 · related: GS-01
- Evidence: "The intended application is internal: agency staff will use the results to design a subsidy for replacing gas water heaters." (1.1); "The study is not intended to support comparative assertions disclosed to the public, and no external critical review was commissioned." (1.1); "The HPWH lowers the climate change result" (Abstract)
- Why it matters: Journal publication would make the comparative statements public, which sits badly with this goal. The draft does not say that three categories cannot show which system is environmentally preferable overall, and does not name journal readers as an audience. The only check reported is by the commissioner's own technical officer.
- To fix: Revise the goal and audience, add that limitation, and decide on a critical review. Check the journal's rules and what ISO 14040 and 14044 require for public comparisons (not checked here). Add funding and competing-interest statements.
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

### Moderate

#### F-009 · IN-02 Sensitivity and uncertainty are addressed · missing information
Moderate · high confidence · good practice · Sections 5.2, 5.3, 6 · related: IN-03
- Evidence: "Three parameters were varied one at a time (Table 5)." (5.2); "No formal uncertainty analysis was performed; the sensitivity cases indicate the range of results." (5.3); "Certified refrigerant recovery at end of life would be a sensible condition of the subsidy." (Section 6)
- Why it matters: Leakage rate, recovery rate (on which a recommendation rests), lifetime, hot water demand and both resource categories are not tested. Single changes do not give the range: a performance factor of 2.0 together with a gas efficiency of 0.75 gives 10,079 against 11,783, only **14%** lower (**8%** with F-001 corrected). The 2035 electricity factor is applied to all 15 years, including those before 2035; say so where the 67% is reported.
- To fix: Add these tests and combined best and worst cases, and reword the statement on range.
- Source: ILCD-PROV 9.3.3 I; LAURENT-2020 sections 3.2 and 4.3 (supporting literature)

#### F-010 · IA-01 Impact categories and methods are named and fit the goal · missing information
Moderate (lowered from major: claims are worded per category, so the risk is unseen trade-offs) · medium confidence · good practice · Section 3 · related: none
- Evidence: "These categories were chosen because the systems differ mainly in energy carrier and in metal and electronics content." (Section 3)
- Looked in: Sections 1, 3, 5.3: the other EF 3.1 categories are neither named nor justified as not relevant.
- Why it matters: Replacing gas burnt in the home with grid electricity may shift other impacts too, and a reader cannot tell whether there are further trade-offs.
- To fix: Report the other categories, or name them and justify leaving them out.
- Source: ILCD-PROV 5.2 II; 6.7 II; 6.7 VII

#### F-011 · LI-01 Data sources are traceable · insufficient transparency
Moderate · high confidence · good practice · Sections 1.2, 1.5, 2, 5.2, 5.3; Tables 1, 2 · related: none
- Evidence: "Installer association records give a typical service life of 15 years for both types" (1.2); "Background data are from ecoinvent 3.10 (cut-off)" (1.5); "within the ranges of the IPCC inventory guidelines" (5.3)
- Looked in: the whole draft: there is no reference list, no dataset names, and no source for the individual emission factors (materials, electricity, gas, transport, end of life, the 2035 value).
- Why it matters: The numbers that produce the results cannot be traced, nor can a reader tell whether the factors rest on the EF 3.1 and AR6 basis stated in Section 3.
- To fix: Add a reference list (standards, database, method, IPCC documents with edition and table, records, monitoring) and a source or dataset for each factor.
- Source: ILCD-PROV 10.3 IV

#### F-012 · SB-02 Exclusions and cut-off rules are stated and justified · potential inconsistency
Moderate · high confidence · good practice · Section 1.3; Table 1 · related: LI-03
- Evidence: "Flows below 1% of mass or energy are cut off, together not exceeding 5%." (1.3); "| Refrigerant R134a, production | kg | 1.1 | 0 | 9.0 |" (Table 1)
- Why it matters: The draft does not say 1% of what. Taken against appliance mass, 1.1 kg is 0.96% of the 115 kg HPWH, so the rule as written would drop a gas whose releases are 7% of the total (14% corrected). Likewise the gas heater's electronics are 0.8% of its mass but 9% of its manufacturing result. No cut flows or achieved coverage are reported. Maintenance, refrigerant top-up and installation materials other than the gas flue are not mentioned.
- To fix: Base the cut-off on environmental relevance or say how it was really applied, list what was cut with estimates, and say how the unmentioned items are treated.
- Source: ILCD-PROV 6.6 V; 6.6 VIII; 7.2.3 I

#### F-013 · SB-03 Time, place and technology coverage · missing information
Moderate · high confidence · good practice · Section 1.5; Table 1 · related: LI-06
- Evidence: "The current Varnholt electricity mix is held constant over the 15 years" (1.5); "material factors, which are continental averages" (1.5); "| Assembly electricity | kWh | 80 | 36 | 0.42 |" (Table 1)
- Why it matters: The year of the grid factor and the continent are not given. Assembly electricity has the same factor as the Varnholt grid (0.42), but the draft does not say that assembly takes place there.
- To fix: Give the reference year, name the region of the material data and the assembly location, and use matching electricity or explain the choice.
- Source: ILCD-PROV 6.8.3 I; 6.8.4 I

#### F-014 · LI-02 Data quality is assessed and the data are plausible · missing information
Moderate · high confidence · good practice · Section 1.5 · related: none
- Evidence: "Bills of materials and monitoring data were judged to be of good quality, and material factors, which are continental averages, of moderate quality." (1.5)
- Why it matters: The electricity factor, gas factor and leakage assumptions, which determine the energy use and refrigerant rows, get no assessment (for the performance factor see F-005). For the monitoring, no spread of efficiencies is given. Question for you: is the hot water demand of the 40 households close to 150 L per day?
- To fix: Assess all main contributors, and report the spread and demand in the monitored households.
- Source: ILCD-PROV 6.9 II; 7.4.2.11 I; 10.3 IV

### Minor

#### F-015 · SB-01 System boundary is stated and consistent · insufficient transparency
Minor (lowered from major: manufacture is under 6% of either total) · low confidence · good practice · Section 1.3; Table 1 · related: none
- Evidence: "production of materials, component manufacture and assembly" (1.3); "Manufacturing data per appliance." (Table 1 caption)
- Why it matters: Table 1 shows materials, a compressor and assembly electricity, but no processing of materials into parts. It may be inside the material factors; the draft does not say.
- To fix: Say where component manufacture is covered, or add it.
- Source: ILCD-PROV 6.6 II

#### F-016 · RC-04 Data and supplements are available as the study says · missing information
Minor · high confidence · good practice · whole draft · related: none
- Evidence: "Bills of materials for 2025 models come from one manufacturer of each appliance type." (1.5)
- Looked in: all sections and Appendix A: no data availability statement and no supplement.
- Why it matters: The results rest on new primary data (bills of materials and monitoring).
- To fix: Add a statement saying what can be shared, in what form, and what is withheld.
- Source: ILCD-PROV 10.3 I

### Notes

None.

## Needs your judgement

- F-004: whether to drop the universal claim or test it, and how far the recommendation may reach.
- F-007: where the HPWH takes its air from, and whether the room effect matters.
- F-008: whether these are public comparative assertions, and whether to commission a review.
- F-009: which further tests are proportionate.
- F-013: whether the data represent the place and period studied.
- F-014: whether the data are good and plausible enough.
- F-015: whether component processing is already in the material factors.

## Could not be assessed

- **F-017 · IN-01 Main contributors and choices** (note). Missing: any breakdown of the resource results, so this cannot be checked: "The higher mineral and metal resource use of the HPWH comes mainly from copper and electronics." (5.1). Provide fossil and mineral and metal results by stage and material. Source: ILCD-PROV 9.2 I
- **F-018 · LI-07 Biogenic carbon, storage and long-term emissions** (note). The foreground lists no biogenic material or storage credit. Missing: the composition of the grid mix and the treatment behind the electricity and end-of-life factors. Provide how biogenic CO2 and any long-term landfill emissions are counted. Source: ILCD-PROV 7.4.3.7 V; 7.4.3.7 VI

## Nothing found

- GS-02 Functional unit and reference flow are stated and used throughout
- GS-06 The modelling approach is stated and applied consistently
- LI-04 Multifunctional processes are handled openly and consistently
- LI-05 Recycling and end-of-life modelling is stated and counts no benefit twice
- IA-02 Characterisation factors and the climate metric are stated
- IA-04 Indicator results are not over-read

Nothing found does not mean correct.

## Skipped

- IA-03 Normalisation and weighting: the study reports no normalised, weighted or single-score results.

## Limits of this check

- State of the rules: ruleset 0.1.0 is a draft, 0 of its 29 rules checked by the maintainer, not validated.
- It checks reporting and internal consistency. It does not verify data against databases, recalculate the inventory or impacts from source data, or check ISO conformity.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.
- Recomputed from your own inputs and matching within rounding: useful heat, final energy, appliance masses, the manufacture, delivery, energy use and end-of-life rows of Table 3, the totals (the rounded gas rows add to 13,563 against 13,564, which is rounding), the percentages in 5.1, Table 5 as built on the base values, and the saving of about 5,300 kg CO2e. The exceptions are F-001 and F-003. Table 4 could not be recomputed (F-006).

## Draft AI-use statement

Adapt this to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
