# LCA Preflight report

Ruleset 0.1.0, DRAFT: 29 rules, 0 of them checked by the maintainer. Not validated.

## Run record

| Item | Record |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0, ruleset 0.1.0 (draft) |
| Date | 2026-12-29 |
| Assistant | Claude, model ID claude-sonnet-5-6 |
| Material given | `study.md`: full text with Tables 1–3 |
| Material not available | No supplement is cited. Datasets, factor sources, maintenance records, company data, the external review report and the inventory behind Table 3 were not provided |
| Permission | Your own study; you state that your co-authors agree to an AI check |
| Comparison | Yes |
| Public comparative claim | Yes, assumed because you plan to submit to a journal (§2.1 says otherwise, see F-008) |
| Claimed framework | "follows the ILCD Handbook" |
| Scope | Attributional, process-based product LCA: covered |
| Findings | 10 major, 10 moderate, 5 minor, 1 note; 4 could not be assessed |

A hosted assistant processes the text on its provider's computers, so clear or remove any confidential or licensed data (for example company data) before sharing further versions.

No score and no accept or reject advice. These are points for the authors to check.

## Findings

Read F-001 to F-003 together. Their combined effect on the headline result is shown at the end of the Major section.

### Major

#### F-001 · GS-02 Functional unit and reference flow are stated and used throughout · calculation error
Major · high confidence · ILCD · §2.2 against Table 1, §3, Table 2 · related: RC-02
- Evidence: "Where a frame's service life is shorter than 60 years, its replacement is counted pro rata." (§2.2); "30 MJ per frame from natural gas" (§3); "four repaintings of 0.6 kg each during the service life of the frame" (§3)
- Why it matters: A pine frame lasts 40 years, so 60 years needs 60/40 = 1.5 frames. Table 1 holds one frame: paint 1.0 + 4 × 0.6 = 3.40 kg over 40 years, drying heat "per frame", 27.0 kg of wood. On this correction alone the wooden total goes from 11.0 to 16.5 kg CO2e.
- To fix: Multiply all wooden-frame flows and credits by 1.5, in every impact category, and state the reference flows (1.5 and 1.0 frames).
- Source: ILCD-PROV 6.4 IX

#### F-002 · RC-02 Numbers, units and bases agree across the study · calculation error
Major · high confidence · ILCD · §3 End of life, Table 2, §6.1, §6.2 · related: LI-05
- Evidence: "the 27.0 kg of wood deliver 334 MJ of heat, which displaces the region's average district heat (0.075 kg CO2e per kWh)" (§3); "| End of life, avoided production | -25.1 | -136.8 |" (Table 2)
- Why it matters: 25.1 is 334 **MJ** × 0.075 per **kWh**. The correct credit is 334 / 3.6 = 92.8 kWh, × 0.075 = 7.0 kg CO2e, so the credit is 3.6 times too large and the wooden total is 29.1, not 11.0. The 23.6 in §6.2 and "about two thirds" in §6.1 (correct: about one fifth) follow from the same error.
- To fix: Convert the units and update the abstract, Tables 2–3, §5–§7. Check the utility's source: if the factor were really per MJ, the unit label would be the error instead.
- Source: ILCD-PROV 10.2 I

#### F-003 · LI-05 Recycling and end-of-life modelling is stated and counts no benefit twice · framework nonconformity
Major · high confidence · ILCD · §2.4, §3 Aluminium frame and End of life · related: GS-06
- Evidence: "contain 30 % post-consumer scrap" (§3); "remelted scrap, which carries only the burdens of collection and remelting" (§3); "90 % of the aluminium is recovered and credited with 8.0 kg CO2e per kilogram (primary ingot avoided, net of remelting)" (§3)
- Why it matters: The 30 % scrap enters without primary burdens, and the end-of-life credit then covers 90 % of all the aluminium, including that share. No rule for sharing the benefit is stated. Crediting only the net amount (recovered minus scrap input) gives 19.0 × (0.90 − 0.30) × 8.0 = 91.2 instead of 136.8 kg CO2e, so aluminium becomes 92.4, not 46.8.
- To fix: State one recycling rule and apply it (for example, a net credit under substitution), and test the alternative. Also say whether 90 % includes remelting losses, what happens to the other 10 %, and whether quality loss applies. Align "average market production" (§2.4) with "primary ingot avoided" (§3).
- Source: ILCD-PROV 6.5.4 I; 7.9.3 VI; 7.9.3 VIII

#### F-004 · RC-03 Abstract and conclusions match the reported results · calculation error
Major · high confidence · ILCD · Abstract against Tables 2 and 3 · related: RC-02
- Evidence: "the wooden frame causes 11 kg CO2e and the aluminium frame 57 kg CO2e" (Abstract); "| Total | 11.0 | 46.8 |" (Table 2)
- Why it matters: The parts give 173.1 + 3.6 + 0.9 + 6.0 − 136.8 = 46.8, not 57. The "76 % lower" in §5 matches 46.8; with 57 it would be 81 %.
- To fix: Replace 57 after recalculating (F-001 to F-003 change both figures).
- Source: ILCD-PROV 10.2 I

#### F-005 · IN-05 Conclusions stay within the goal, scope and limitations · framework nonconformity
Major · high confidence · ILCD · §7 against §2.1 · related: none
- Evidence: "The board should also replace the serviceable aluminium frames in its other buildings with wooden ones to lower the climate impact of those buildings." (§7); "The goal is to support the cooperative board's choice of frame material for the 240 windows." (§2.1)
- Why it matters: The study compares new frames for the 240 windows. It does not model keeping a serviceable frame against replacing it. Replacement adds a new wooden frame's burdens, while the old frame's production emissions have already occurred, so the advice could well increase emissions.
- To fix: Delete the sentence, or add a separate keep-or-replace assessment of those buildings.
- Source: ILCD-PROV 9.4 I

#### F-006 · IN-02 Sensitivity and uncertainty are addressed for what drives the results · framework nonconformity
Major (raised from moderate: the ranking can reverse) · high confidence · ILCD · §1, §6.2 · related: none
- Evidence: "Published results depend strongly on how service life, recycling and energy recovery are modelled" (§1); "Three cases were tested for climate change." (§6.2)
- Why it matters: Service life (rated only "moderate" quality) and the recycling rule are not tested, nor is the aluminium ingot factor or the grid factor. With F-001 and F-002 corrected and aluminium left at 46.8, two of your own three cases reverse the ranking (halved heat factor: about 48.9; six-year repainting: about 48.8), and so does a pine life below about 37 years. With F-003 also corrected, none of the three cases reverses it.
- To fix: After correcting, test service lives, recycling rule and main factors, also in combination and for the other categories.
- Source: ILCD-PROV 9.3.3 I; LAURENT-2020 sections 3.2 and 4.3

#### F-007 · IN-03 Differences between alternatives are supported · framework nonconformity
Major · high confidence · ILCD · §5, §6.2, §7 · related: none
- Evidence: "painted pine frames give clearly lower climate change, acidification and fossil resource results" (§7); "aluminium is somewhat better for photochemical ozone formation" (§7); "The ranking does not change in any of these cases." (§6.2)
- Why it matters: There is no uncertainty analysis, and no scenario at all for acidification, ozone formation or fossil resources. The climate scenarios start from the values that F-001 to F-003 put in question.
- To fix: Support each comparative statement with scenarios or uncertainty analysis, or weaken it ("clearly", "somewhat better").
- Source: ILCD-PROV 6.10 III; 6.10 XII; LAURENT-2020 section 4.3.2

#### F-008 · GS-05 Public comparative claims carry the required safeguards · framework nonconformity
Major · medium confidence (rests on your plan to publish) · ILCD · Abstract, §2.1, §6.3, §7 · related: none
- Evidence: "The results are not intended for publication." (§2.1); "Wooden frames are recommended for the renovation." (Abstract); "The report was reviewed by one independent external LCA expert." (§2.1)
- Why it matters: A journal article makes this a published comparison, which contradicts §2.1. Only four categories were assessed, yet the text never says that this cannot show overall environmental preference. It gives no reviewer, review type, outcome or statement on weighting.
- To fix: Rewrite §2.1, add the limitation next to the recommendation (abstract and conclusions), say that no weighting was used, and check which review ILCD asks for in a public comparison (this tool has not assessed that).
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

#### F-009 · IA-01 Impact categories and methods are named, versioned and fit the goal · framework nonconformity
Major · medium confidence · ILCD · §4, §6.3 · related: none
- Evidence: "Four categories from the EF 3.1 set were chosen with the board" (§4); "Toxicity and the depletion of mineral and metal resources were not assessed." (§6.3)
- Why it matters: Choosing with the board does not show that the other categories are environmentally irrelevant. Apart from toxicity and mineral and metal resources, the omitted categories are not even named, and for timber against metal they could change the conclusion.
- To fix: Report the full EF 3.1 set, or justify each omission on relevance (consider land use, particulate matter, toxicity and mineral and metal resources).
- Source: ILCD-PROV 6.7 I; 6.7 II; 6.7 VII; 10.3 IV

#### F-010 · RC-01 Enough is disclosed to repeat the study · framework nonconformity
Major (raised from moderate: half the comparison cannot be repeated) · high confidence · ILCD · Table 1, Table 3 · related: RC-02
- Evidence: "Table 1. Inventory per functional unit." (§3); "Transport to site, 260 km by lorry (tkm)" (Table 1); "Repainting every six instead of every eight years" (§6.2)
- Why it matters: Table 1 gives climate factors only, so acidification, ozone formation and fossil results cannot be recalculated, and no full inventory results are given. The 8.03 tkm appears to be (27.0 + 3.40 + 0.50) kg × 260 km, which counts all maintenance paint as delivered with the frame, without saying so. The eight-year repainting interval is not stated in the methods.
- To fix: Add a supplement with datasets, flows per unit process, factors per category, full inventory results and the calculations.
- Source: ILCD-PROV 10.3 I; 6.2.2 I

#### How F-001 to F-003 combine (climate change, kg CO2e)

This is arithmetic on your own figures, to show what is at stake. It does not replace rerunning your model.

| Case | Wood | Aluminium | Wood lower by |
|---|---|---|---|
| As submitted | 11.0 | 46.8 | 76 % |
| F-001 only (1.5 frames) | 16.5 | 46.8 | 65 % |
| F-002 only (units) | 29.1 | 46.8 | 38 % |
| F-001 + F-002 | 43.7 | 46.8 | 7 % |
| F-003 only (net credit) | 11.0 | 92.4 | 88 % |
| All three | 43.7 | 92.4 | 53 % |

Wood stays lower in each case, but by anything from 7 % to 88 %. The recycling rule you choose decides whether the margin is narrow or wide.

### Moderate

#### F-011 · GS-04 Compared systems are modelled on the same basis · potential inconsistency
Moderate (lowered from major: the size is likely limited) · medium confidence · ILCD · §2.2, §2.3 · related: none
- Evidence: "The glazing unit, steel hardware and installation sealants are identical in both windows and are excluded." (§2.3); "the service life is 40 years for painted pine frames and 60 years for aluminium frames" (§2.2)
- Why it matters: Parts identical in kind are not identical in amount if replacing the pine frame at year 40 also uses new sealants, hardware or glazing, or extra removal and installation work.
- To fix: Say what is reused at replacement, and include whatever is not.
- Source: ILCD-PROV 6.10 II; 6.10 V

#### F-012 · GS-04 Compared systems are modelled on the same basis · potential inconsistency
Moderate (lowered from major: the size is likely limited) · medium confidence · ILCD · §2.4, §3 End of life · related: LI-04
- Evidence: "the 27.0 kg of wood deliver 334 MJ of heat" (§3); "The thermal break, coating and gaskets are burned, which adds 6.0 kg CO2e." (§3); "the paint film and gaskets add 3.6 kg CO2e" (§3)
- Why it matters: Heat is credited for the wood only. No recovery is mentioned for the other burned parts, of which the aluminium frame has 1.80 + 0.45 + 0.50 = 2.75 kg.
- To fix: Say where these parts are burned, and apply the same recovery rule to both frames.
- Source: ILCD-PROV 6.10 II; 9.4 I

#### F-013 · IN-01 The main contributors and choices are identified · missing information
Moderate · high confidence · ILCD · §5, §6.1 · related: none
- Evidence: "Aluminium is lower in photochemical ozone formation, mainly because the wooden frame is painted repeatedly." (§5). Looked in §5 and §6.1: contributions are given for climate change only.
- Why it matters: The stated cause cannot be checked, and the drivers of three of the four results are unknown.
- To fix: Add a contribution table for every category.
- Source: ILCD-PROV 9.2 I

#### F-014 · LI-01 Data sources are traceable · insufficient transparency
Moderate · high confidence · ILCD · §1, §2.5, §3 · related: none
- Evidence: "Sawn and planed pine is modelled with an ecoinvent 3.10 sawnwood dataset." (§3); "the district heat factor was supplied by the regional utility" (§2.5). Looked in the whole text: no dataset names, no ecoinvent system model, no reference list.
- Why it matters: The factors that drive the results (8.6, 0.6, 2.0, 8.0, 0.075, the grid mix and Table 1) cannot be traced, and the claim about published results in §1 cites nothing.
- To fix: Name every dataset and the system model, give source, year and method for each factor (including the utility's), and add references.
- Source: ILCD-PROV 7.3 I; 7.3 II; 10.3 IV

#### F-015 · LI-03 Missing data, proxies and estimates are disclosed · missing information
Moderate · high confidence · ILCD · §3 · related: none
- Evidence: "90 % of the aluminium is recovered" (§3); "With a heating value of 16.5 MJ/kg and a heat recovery efficiency of 75 %" (§3); "which adds 6.0 kg CO2e" (§3)
- Why it matters: The recovery rate, heating value, efficiency and both combustion values (3.6 and 6.0) have no stated basis, and no proxies or remaining data gaps are listed.
- To fix: Give the basis of each assumption and add a short list of proxies and gaps, or state that there are none.
- Source: ILCD-PROV 7.4.2.11 III; 7.4.2.11 IV; 7.8 VI

#### F-016 · LI-02 Data quality is assessed and the data are plausible · missing information
Moderate · medium confidence · ILCD · §2.5 · related: none
- Evidence: "Data quality is judged good for masses and electricity and moderate for service lives" (§2.5); "provided by the two window makers for their 2025 production" (§2.5)
- Why it matters: The emission factors behind the largest contributions are not assessed, nor are completeness or precision. It is not said which maker supplied which frame or how their data were combined.
- To fix: Extend the assessment to the main background data and describe the foreground sample.
- Source: ILCD-PROV 6.9 II; 10.3 IV

#### F-017 · LI-06 Electricity modelling is stated and consistent · missing information
Moderate · high confidence · ILCD · §3 below Table 1 · related: SB-03
- Evidence: "Electricity is modelled with the national grid mix (0.40 kg CO2e/kWh)." (§3)
- Why it matters: Country, reference year and dataset are not given, although joinery electricity (10.0 kg CO2e) is the largest single burden of the wooden frame apart from the combustion release.
- To fix: Name country, year, dataset and source.
- Source: ILCD-PROV 10.3 IV; 6.8.3 II

#### F-018 · SB-02 Exclusions and cut-off rules are stated and justified · missing information
Moderate · high confidence · ILCD · §2.3, §2.4 · related: IN-04
- Evidence: "The inventory covers at least 95 % of the mass and of the estimated impact of each frame." (§2.4)
- Why it matters: There is no cut-off rule and no account of how the impact coverage was estimated or what the rest is. Installation on site, packaging, capital goods and manufacturing wastes other than timber offcuts are not mentioned. No completeness or consistency check is reported.
- To fix: State the cut-off rule, list each exclusion with its reason and estimate, and add a short completeness and consistency check.
- Source: ILCD-PROV 6.6 V; 6.6 VIII; 7.2.3 I

#### F-019 · SB-03 Time, place and technology coverage are stated and matched by the data · insufficient transparency
Moderate · medium confidence · ILCD · §2.5, §6.3 · related: none
- Evidence: "Background data represent European production" (§2.5); "the region's energy system" (§6.3)
- Why it matters: No study reference year, country or technology description is given. End-of-life credits arise 40 to 60 years ahead but use present-day factors, without discussion.
- To fix: State the coverage, and discuss or test future heat and aluminium production.
- Source: ILCD-PROV 6.8.2 I; 6.8.3 I; 6.8.4 I

#### F-020 · SB-01 The system boundary is stated and consistent across the study · framework nonconformity
Moderate (lowered from major: the stages are listed in the text) · medium confidence · ILCD · §2.3 · related: none
- Evidence: "Included are the production of frame materials and gaskets, manufacture of the frame, transport to site, maintenance painting and end of life." (§2.3). Looked in the whole file: no diagram, figure or caption.
- Why it matters: An ILCD study needs a schematic boundary diagram.
- To fix: Add one that shows included and excluded processes and the credited systems.
- Source: ILCD-PROV 6.6 IV

### Minor

#### F-021 · GS-01 The goal of the study is stated · missing information
Minor (lowered from moderate: journal statements may cover it) · medium confidence · ILCD · §2.1 · related: none
- Evidence: "The goal is to support the cooperative board's choice of frame material for the 240 windows." (§2.1). Looked in the whole text: no commissioner, funder or competing-interest statement.
- Why it matters: Readers cannot tell who commissioned the study or what interest the data suppliers have.
- To fix: Add commissioner, funding and competing interests, including the window makers' role.
- Source: ILCD-PROV 5.2 VII

#### F-022 · GS-03 Compared alternatives deliver the same function · insufficient transparency
Minor (lowered from major: equivalence is stated, only its evidence is missing) · medium confidence · ILCD · §2.2, §2.3 · related: none
- Evidence: "Because both designs reach the same whole-window U-value with the same glazing, heating energy in use does not differ and is excluded as well." (§2.3)
- Why it matters: No frame U-values, frame widths or calculation are given. If widths differ, daylight and solar gain differ even at the same U-value.
- To fix: Give the U-value calculation and frame dimensions, or discuss the difference.
- Source: ILCD-PROV 6.10 VIII

#### F-023 · LI-07 Biogenic carbon, storage and long-term emissions are handled openly · insufficient transparency
Minor (lowered from major: the accounting itself is stated and balances) · medium confidence · ILCD · §2.4 · related: none
- Evidence: "The pine comes from a sustainably managed forest with a stable carbon stock, so no land-use change is modelled." (§2.4)
- Why it matters: The reason for leaving out land-use change rests on an unsupported assertion.
- To fix: Give the wood's origin and the evidence (for example certification or forest inventory data).
- Source: ILCD-PROV 7.4.3.6 III

#### F-024 · IA-02 Characterisation factors and the climate metric are stated · insufficient transparency
Minor · medium confidence · ILCD · §2.5, §4, Table 1 · related: none
- Evidence: "For climate change, the EF 3.1 factors are used" (§4); "supplied by the regional utility" (§2.5)
- Why it matters: Table 1 and §3 use ready-made kg CO2e values. It is not said that all of them, especially the utility's heat factor and the grid factor, use EF 3.1, the same time horizon and comparable upstream coverage. The time horizon is not stated.
- To fix: State the horizon and confirm, or correct, the basis of each factor.
- Source: ILCD-PROV 10.3 IV

#### F-025 · RC-04 Data and supplements are available as the study says · missing information
Minor · high confidence · good practice · end of manuscript · related: none
- Looked in: the whole file. No data availability statement and no supplement.
- Why it matters: The results rest on new company data and maintenance records.
- To fix: Add a statement, preferably with the inventory in a spreadsheet or repository, noting what is confidential or licensed.
- Source: ILCD-PROV 10.3 I (MAY)

### Notes

#### F-026 · GS-02 Functional unit and reference flow are stated and used throughout · methodological choice
Note · medium confidence · ILCD · §2.2 · related: IN-02
- Evidence: "its replacement is counted pro rata" (§2.2)
- Why it matters: Pro rata is a legitimate choice, but a building owner installs whole frames. With two pine frames and F-002 corrected, wood is about 58.3 kg CO2e: above aluminium at 46.8, below it at 92.4.
- To fix: Justify pro rata and show the whole-frame case.
- Source: ILCD-PROV 6.4 IX

## Needs your judgement

- F-005: whether any evidence supports replacing serviceable frames; on the present study it does not.
- F-006: which assumptions and ranges to test.
- F-007: how strong the comparative wording can be after recalculation.
- F-008: whether this is a public comparative assertion, and which critical review it then needs.
- F-016: whether the data are good enough for the main contributors.
- F-019: whether European and present-day data represent your region and the end-of-life years.
- F-022: whether the two frames are equivalent for residents.
- F-026: pro rata or whole frames.
- F-030: whether the maintenance records support 40 and 60 years.

## Could not be assessed

#### F-027 · RC-02 Numbers, units and bases agree across the study · cannot assess
Note · high confidence that it cannot be checked · ILCD · Table 3
- Evidence: "| Acidification | mol H+ eq | 0.14 | 0.31 |" and "| Resource use, fossils | MJ | 190 | 640 |" (Table 3)
- Missing: the inventory and factors behind the three non-climate results. Recalculate them: F-001 to F-003 probably affect them too. If they come from the same one-frame quantities, the 1.5 factor alone would give wood about 0.21, 0.24 (ozone formation) and 285 MJ, which would widen aluminium's ozone advantage from 0.04 to 0.12.
- Provide: per-category contributions for both frames.

#### F-028 · LI-01 Data sources are traceable · cannot assess
Note · medium confidence that there is a risk · ILCD · §3 Wooden frame
- Evidence: "The kiln drying heat reported by the joinery's sawmill, 30 MJ per frame from natural gas, is added." (§3)
- Missing: whether the sawnwood dataset already includes drying. If so, 30 × 0.070 = 2.1 kg CO2e per frame is counted twice.
- Provide: the dataset name and its process description.

#### F-029 · SB-02 Exclusions and cut-off rules are stated and justified · cannot assess
Note · medium confidence that something is missing · ILCD · §3 End of life, Table 2
- Evidence: "Removal and transport to the treatment plants are covered by the treatment data." (§3)
- Missing: the treatment data. The wooden frame's 47.8 is exactly 44.2 (CO2 from the wood's carbon) + 3.6 (paint film and gaskets), so no removal or transport of the wood is visible.
- Provide: the treatment datasets and the amounts for removal and transport.

#### F-030 · LI-02 Data quality is assessed and the data are plausible · cannot assess
Note · high confidence that it cannot be checked · ILCD · §2.2, §2.5
- Evidence: "Service lives and repainting intervals come from the cooperative's maintenance records for comparable blocks." (§2.5)
- Missing: how many frames, over what period, and how end of life was defined or extrapolated.
- Provide: a summary of the records.

## Nothing found

- IA-04: Indicator results are not over-read.

Nothing found does not mean correct.

## Skipped

- IA-03: the study reports no normalised, weighted or single-score results.

## Limits of this check

- Ruleset 0.1.0 is a draft: 29 rules, none checked by the maintainer, not validated.
- It checks reporting and internal consistency. It does not verify data against databases, recalculate the inventory or impacts with your model, or check ISO conformity.
- Arithmetic that agrees on rechecking: the Table 2 sums and material subtotals, the 8.20 profile factor, the 3.40 kg of paint, the 44.2 kg CO2 uptake, the 136.8 credit (as arithmetic), the 76 %, and the 62.0 and 23.6 sensitivity results (23.6 repeats the F-002 error). For six-year repainting I get 14.4 from paint alone, against "about 14.5".
- An assistant can miss things, misread tables and misquote. Check each finding against the study.

## Draft AI-use statement

For the authors to adapt to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude (claude-sonnet-5-6) on 2026-12-29 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
