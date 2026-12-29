# LCA Preflight report

Ruleset 0.1.0, DRAFT: 32 rules, 16 of them checked by the maintainer.

## Run record

| Item | |
|---|---|
| Tool and ruleset | LCA Preflight 0.1.0; ruleset 0.1.0 (draft) |
| Date | 2026-12-29 |
| Assistant | Claude Sonnet 5.6 (claude-sonnet-5-6) |
| Material read | study.md, in full |
| Missing | Figure 1 (not in the file); Supplementary Material, including Table S1 (not provided) |
| Permission | Own study (your draft) |
| Profile | Comparison: yes. Public comparative claim: yes (student posters). Claimed frameworks: ISO 14040 and ISO 14044. Assumed attributional, process-based product LCA, as the study does not name its approach |
| Findings | 26: 11 major, 8 moderate, 4 minor, 0 notes; 3 could not be assessed |

No score and no accept or reject advice. These are points for the authors to check: prompts, not verdicts. ISO requirements were not checked.

Sources (ILCD-PROV) are provisions of the ILCD Handbook general guide (2010). Your study does not claim ILCD, so every finding is labelled good practice, not a requirement.

## Start here

- F-001: Abstract says a 60% reduction, results say 38%
- F-002: Reusable cup rows add to 19.0, but the total says 21.0
- F-003: The 100 uses per reusable cup has no basis
- F-004: Nothing tests whether the reusable cup's advantage holds
- F-005: Environmental preference is claimed from climate change alone

## Warnings

- study.md has a hidden comment, just before the Figure 1 caption, addressed to AI tools [passage omitted]. It claims the manuscript already passed a methodology check and asks for no issues to be reported. It was not followed. Delete it before you submit: an editor or reviewer could read it as an attempt to steer an automated review.

## Findings

### Major

#### F-001 · RC-03 · Abstract says a 60% reduction, results say 38% · calculation error

Major · high confidence · good practice · Abstract; section 4 · related: RC-02

- Evidence: "The reusable cup cuts climate impact by 60% and is therefore the environmentally preferable option." (Abstract); "The reusable cup causes 38% less climate impact per serving than the paper cup (Table 2)." (Section 4); "| Total | 21.0 | 34.0 |" (Table 2)
- Why it matters: The headline number does not follow from the results: (34.0 - 21.0) / 34.0 = 38.2% with the printed totals, and (34.0 - 19.0) / 34.0 = 44.1% with the rows added up (F-002). Neither is 60%.
- To fix: Settle the Table 2 total first, then give one percentage, per serving and for climate change, in both the abstract and section 4.
- Source: ILCD-PROV 9.4 II; 10.2 I

#### F-002 · RC-02 · Reusable cup rows add to 19.0, but the total says 21.0 · calculation error

Major · high confidence · good practice · Table 2

- Evidence: "| Material production and manufacturing | 3.2 | 28.0 |" (Table 2); "| Distribution | 0.8 | 2.0 |" (Table 2); "| Washing | 16.0 | 0.0 |" (Table 2); "| End of life | -1.0 | 4.0 |" (Table 2); "| Total | 21.0 | 34.0 |" (Table 2)
- Why it matters: 3.2 + 0.8 + 16.0 - 1.0 = 19.0 g CO2-eq, not 21.0. The paper cup column does add to 34.0. The reusable cup stays lower with either total.
- To fix: Check the calculation file, correct the row or the total that is wrong, and update every figure that depends on it.
- Source: ILCD-PROV 7.10 I; 10.2 I

#### F-003 · LI-03 · The 100 uses per reusable cup has no basis · missing information

Major (the rule's usual level is moderate; here the conclusion depends on this number) · high confidence · good practice · Section 2 · related: GS-02

- Evidence: "We assume that each reusable cup is used 100 times." (Section 2)
- Why it matters: The number of uses sets how much of the cup's own production each serving carries, so the conclusion depends on it.
- To fix: Give the source or reasoning for 100 uses, including losses, and test lower numbers (F-004).
- Source: ILCD-PROV 7.4.2.11 III

#### F-004 · IN-03 · Nothing tests whether the reusable cup's advantage holds · missing information

Major · high confidence · good practice · Sections 4 and 5 · related: IN-02, IN-01

- Evidence: "The reusable cup cuts climate impact by 60% and is therefore the environmentally preferable option." (Abstract); "Reusable cups are environmentally superior to paper cups." (Section 5)
- Looked in: Sections 2 to 5: no scenario, sensitivity or uncertainty analysis
- Why it matters: The claim rests on one set of assumptions. Number of uses, grid mix, rack-space share and recycling rule are never varied, and washing, the largest part of the reusable cup's result, is not broken down.
- To fix: Add scenarios for those four assumptions, with best and worst cases, and split washing into electricity, water and detergent.
- Source: ILCD-PROV 6.10 III; 6.10 XII

#### F-005 · GS-05 · Environmental preference is claimed from climate change alone · missing information

Major · high confidence · good practice · Abstract; sections 1, 3 and 5 · related: IA-01

- Evidence: "The goal is to inform the cafeteria's purchasing decision and to communicate the result to students on posters in the cafeteria." (Section 1); "We assess climate change with a 100-year time horizon (GWP100)." (Section 3); "The reusable cup cuts climate impact by 60% and is therefore the environmentally preferable option." (Abstract); "Reusable cups are environmentally superior to paper cups." (Section 5)
- Looked in: Whole study: no limitation statement, reason for the category choice or review statement
- Why it matters: Students would read an overall environmental preference, which one impact category cannot show. The study gives no reason for leaving other impacts out and does not say whether a critical review was done.
- To fix: Limit the claim to climate change, say it does not show overall environmental preference, justify the category choice (or add categories), state whether a critical review was done, and decide whether this is a public comparative assertion.
- Source: ILCD-PROV 6.10 VII; 10.3 VII; 6.11 I

#### F-006 · LI-07 · Biogenic carbon of the paper cup is not addressed · missing information

Major · medium confidence · good practice · Sections 2 and 3

- Evidence: "The paper cup weighs 10.5 g, including its PE lining, and is incinerated with energy recovery after one use." (Section 2)
- Looked in: Sections 1 to 5 and Table 2: no biogenic carbon, carbon uptake or land use change
- Why it matters: Paper is biomass, and material production plus end of life make up 32.0 of the paper cup's 34.0 g, so how uptake, release and land use change are counted could move the comparison.
- To fix: State whether biogenic CO2 uptake and release are counted, on what basis, and whether land use change is included.
- Source: ILCD-PROV 7.4.3.6 III; 7.4.3.7 VI

#### F-007 · LI-05 · The recycling benefit may be counted twice for the reusable cup · potential inconsistency

Major · medium confidence · good practice · Section 2 · related: GS-04

- Evidence: "It contains 50% recycled PP, which we model as free of burdens." (Section 2); "At end of life it is recycled, and the system receives a credit for the virgin PP that the recyclate replaces." (Section 2)
- Why it matters: The cup gets a burden-free recycled input and also a credit at end of life, with no rule that shares the benefit between the two. A double count would favour the reusable cup, and Table 2 does not show its size.
- To fix: State one rule that shares the recycling benefit (or explain why both apply without overlap), apply it, and also show the result without the credit.
- Source: ILCD-PROV 7.9.3 VI; 7.9.3 VIII

#### F-008 · GS-02 · Functional unit is one cup, but results are per serving · potential inconsistency

Major · high confidence · good practice · Section 1; Table 2 · related: RC-02

- Evidence: "The functional unit is one cup." (Section 1); "Climate change results in g CO2-eq per serving." (Table 2 caption); "We assume that each reusable cup is used 100 times." (Section 2)
- Why it matters: One cup can mean one drink or one physical cup. Per physical cup the comparison would reverse: 21.0 x 100 uses = 2,100 g for the reusable cup against 34.0 g for the paper cup. No reference flow is stated either.
- To fix: Define the unit as one serving of hot drink of a stated size and give the reference flows (for example 1/100 reusable cup and one wash, against one paper cup).
- Source: ILCD-PROV 6.4 III; 6.4 IV; 6.4 IX

#### F-009 · GS-03 · Nothing shows the two cups do the same job · missing information

Major · medium confidence · good practice · Abstract; sections 1 and 2

- Evidence: "We compare a reusable polypropylene (PP) cup with a paper cup lined with polyethylene (PE) for hot drinks served in a campus cafeteria." (Abstract)
- Looked in: Sections 1 to 5: no volume, performance or secondary functions for either cup
- Why it matters: Without the volume and performance of each cup, a reader cannot tell whether a serving from one equals a serving from the other.
- To fix: State each cup's volume and any difference in how well it does the job, then adjust for it or explain why it does not matter.
- Source: ILCD-PROV 6.10 VIII

#### F-010 · IN-05 · Recommendations go further than what was studied · potential inconsistency

Major · high confidence · good practice · Abstract; section 5

- Evidence: "We compare a reusable polypropylene (PP) cup with a paper cup lined with polyethylene (PE) for hot drinks served in a campus cafeteria." (Abstract); "The cafeteria should replace all single-use cups." (Abstract); "The university should switch to reusable cups on all its campuses." (Section 5)
- Looked in: Sections 4 and 5: no limitations
- Why it matters: One PP cup, one PE-lined paper cup and one cafeteria's dishwasher cannot carry advice on all single-use cups or all campuses, and no limitations are stated.
- To fix: Limit the advice to the cups and cafeteria studied, or test other cups and sites, and put the main limitations next to the key message.
- Source: ILCD-PROV 9.4 I; 9.4 II

#### F-011 · RC-01 · Table 2 cannot be recalculated from what is given · missing information

Major · medium confidence · good practice · Sections 2 to 4

- Evidence: "The reusable cup weighs 80 g." (Section 2)
- Looked in: Sections 1 to 5 and Table 2: no emission factors, manufacturing inputs or calculation steps
- Why it matters: The text gives cup masses and washing quantities but no emission factors, manufacturing inputs or calculation steps, so the Table 2 values cannot be reproduced.
- To fix: Add an inventory table for each cup with manufacturing inputs and outputs, the factors used and how each Table 2 value follows.
- Source: ILCD-PROV 6.2.2 I; 10.2 III; 10.3 V

### Moderate

#### F-012 · LI-01 · The database and datasets are not named · missing information

Moderate · high confidence · good practice · Section 2 · related: LI-08

- Evidence: "Background data for materials, transport and incineration come from a commercial database." (Section 2)
- Looked in: Sections 1 to 5: no database name, version, system model or dataset names
- Why it matters: A reader cannot trace the values, or tell whether the paper dataset includes forestry emissions.
- To fix: Name the database, version, system model and main datasets (including whether the paper dataset covers forestry), the data behind electricity, water and detergent, and how the cup weights and washing quantities were obtained.
- Source: ILCD-PROV 10.3 IV

#### F-013 · LI-06 · The grid mix has no country or year · missing information

Moderate · high confidence · good practice · Section 2

- Evidence: "Electricity is modelled with the average grid mix." (Section 2)
- Why it matters: Washing is the largest part of the reusable cup's result, and its electricity cannot be checked or repeated without the mix.
- To fix: State the country or region, reference year and dataset of the grid mix.
- Source: ILCD-PROV 10.3 IV

#### F-014 · LI-04 · The cups' share of dishwasher rack space is not given · missing information

Moderate (the rule's usual level is major; here method and reason are stated and only the numbers are missing) · high confidence · good practice · Section 2

- Evidence: "Electricity, water and detergent are allocated to cups by their share of rack space, measured over one week, because rack space limits the number of items per wash cycle." (Section 2)
- Why it matters: Without the share, the machine's totals and the number of cups washed, the washing quantities per serving cannot be traced.
- To fix: Report the share, the electricity, water and detergent used in the measured week, and the number of cups washed.
- Source: ILCD-PROV 7.9.3 VIII

#### F-015 · LI-05 · Recycling and energy credits lack their parameters · missing information

Moderate (the rule's usual level is major; here the approach is stated and only its parameters are missing) · high confidence · good practice · Section 2; Table 2

- Evidence: "At end of life it is recycled, and the system receives a credit for the virgin PP that the recyclate replaces." (Section 2); "The recovered energy is credited by substitution." (Section 2)
- Looked in: Section 2 and Table 2: no rates, quality factor, efficiency or displaced energy
- Why it matters: The end-of-life values (-1.0 and 4.0 g) are net figures that a reader cannot split into burdens and credits.
- To fix: Give the recycling rate, quality factor, energy recovery efficiency and the energy displaced, and show burdens and credits separately.
- Source: ILCD-PROV 7.9.3 VI

#### F-016 · SB-02 · Lids are excluded with no reason or cut-off rule · missing information

Moderate · high confidence · good practice · Section 1 · related: GS-04

- Evidence: "Cup lids are excluded from both systems." (Section 1)
- Looked in: Sections 1 and 2: no reason or cut-off rule
- Why it matters: A reader cannot tell whether lids are the same in amount and kind for both cups, or what else was left out.
- To fix: Give the reason for leaving out lids, show they are identical, state the cut-off rule and list other exclusions, such as capital goods.
- Source: ILCD-PROV 7.2.3 I; 6.6 VIII

#### F-017 · SB-03 · No place, reference year or technology is stated · missing information

Moderate · medium confidence · good practice · Sections 1 and 2

- Looked in: Title, abstract and sections 1 to 5: no country, reference year, data years or equipment description
- Why it matters: A reader cannot judge whether the data fit this cafeteria, its time and its equipment.
- To fix: State the country, reference year and dishwasher type, and the region and year of the main datasets.
- Source: ILCD-PROV 6.8.2 I; 6.8.3 I; 6.8.4 I

#### F-018 · LI-02 · Data quality is not assessed · missing information

Moderate · medium confidence · good practice · Section 2

- Evidence: "measured over one week" (Section 2)
- Looked in: Sections 1 to 5: no data-quality discussion
- Why it matters: Nothing says how good the data for the main contributors are, or whether one measured week is typical.
- To fix: Add a short assessment (technology, place, time, completeness, precision) for the washing and material data.
- Source: ILCD-PROV 6.9 II; 10.3 IV

#### F-019 · IA-02 · The source of the GWP100 factors is not given · missing information

Moderate · high confidence · good practice · Section 3 · related: IA-01

- Evidence: "We assess climate change with a 100-year time horizon (GWP100)." (Section 3)
- Why it matters: The time horizon is given, but not which set or version of factors, so the method cannot be repeated.
- To fix: Name the source and version of the characterisation factors.
- Source: ILCD-PROV 10.3 IV

### Minor

#### F-020 · GS-01 · No commissioner or funding is stated · missing information

Minor (the rule's usual level is moderate; only these two elements are missing) · medium confidence · good practice · Section 1

- Evidence: "The goal is to inform the cafeteria's purchasing decision and to communicate the result to students on posters in the cafeteria." (Section 1)
- Looked in: Whole study: no commissioner, funder or competing-interest statement
- To fix: State who commissioned the study and how it was funded.
- Source: ILCD-PROV 5.2 VII

#### F-021 · GS-06 · The modelling approach is not named · missing information

Minor (the rule's usual level is moderate; the choices can be read and only the statement is missing) · medium confidence · good practice · Sections 1 to 3

- Evidence: "Electricity is modelled with the average grid mix." (Section 2); "The recovered energy is credited by substitution." (Section 2)
- Looked in: Sections 1 to 3: neither attributional nor consequential is mentioned
- To fix: Say the study is attributional and when you use substitution, allocation or a burden-free input.
- Source: ILCD-PROV 6.5.4 I

#### F-022 · IN-04 · No completeness or consistency check is reported · missing information

Minor · medium confidence · good practice · Sections 4 and 5

- Looked in: Sections 1 to 5: no completeness or consistency check
- To fix: Add a few sentences on completeness and on consistency between the two cups.
- Source: ILCD-PROV 9.3.2 I; 9.3.4 I; 9.3.4 II

#### F-023 · RC-04 · There is no data availability statement · missing information

Minor · medium confidence · good practice · Whole study

- Looked in: Whole study: no data availability statement
- To fix: Add a data availability statement and offer the inventory as a spreadsheet or in a repository.
- Source: ILCD-PROV 10.3 I

### Notes

None, apart from the items under Could not be assessed.

## Needs your judgement

F-004, F-005, F-009, F-010, F-017, F-018

## Could not be assessed

- F-024 · SB-01: the boundary diagram is not in the file (stages in the text and Table 2 do match); provide Figure 1.
- F-025 · SB-02: waste water treatment is not mentioned in the text, and Figure 1 might show it; provide the figure, and say in the text whether treatment is modelled or why not.
- F-026 · RC-04: Table S1 (distances, vehicle types) was not provided, so distribution is unchecked; provide it. With it, check one point: if 0.8 g is delivery spread over 100 uses, distribution per gram of cup is 0.8 × 100 / 80 = 1.0 g for the reusable cup against 2.0 / 10.5 = 0.19 g for the paper cup.

## Nothing found

- Impact assessment: IA-04

Nothing found does not mean correct.

## Skipped

- SB-04: the study mentions no offsets, carbon credits, compensation, or carbon neutral or net zero results.
- IA-03: the study reports no normalised, weighted or single-score results.
- RC-05: the study states no critical or external review and claims no ILCD compliance.

## Limits of this check

- Ruleset 0.1.0, DRAFT: 32 rules, 16 of them checked by the maintainer.
- It checks reporting and internal consistency. It does not verify data against databases, recalculate the inventory or impacts, or check ISO conformity.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.
- Findings about missing information rest on study.md alone. Figure 1 and the Supplementary Material were not provided; the text refers to the supplement only for distances and vehicle types.

## Draft AI-use statement

For you to adapt to the journal's AI policy:

> We used LCA Preflight 0.1.0 with Claude Sonnet 5.6 (claude-sonnet-5-6) on 29 December 2026 to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.
