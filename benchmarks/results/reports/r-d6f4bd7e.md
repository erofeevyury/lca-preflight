# Pre-submission check: Quorvane Arc 14 laptop LCA

**Severity**
- **Critical:** changes a headline result or main conclusion, or is a claim that cannot stand.
- **Major:** fix before submission; affects results, conformity or a reader's ability to verify.
- **Moderate:** should be fixed; effect likely limited.
- **Minor:** clarity or completeness.

**Confidence** is how sure I am that the point is a real problem.

**Basis:** the study text only. I had no supplier declarations, datasets or measurements. Points about the ILCD Handbook and ISO 14044 come from my background knowledge; check them against the texts before acting.

## Main points

- The abstract gives 240 kg CO2e; the results give 204.
- The adapter efficiency is applied the wrong way round.
- The replacement battery is missing.
- The chips may be counted twice.
- The closing "low-impact" comparison has no support.
- The goal, audience and review are set up for an internal study, not a journal article.

## What the corrections would do

Columns are cumulative.

| | As written | Adapter corrected | Plus replacement battery | Plus chip row dropped (illustration, see item 3) |
|---|---|---|---|---|
| Total climate change, kg CO2e | 204 | 218 | 224 | 173 |
| Use electricity, kg CO2e (share) | 47.9 (23%) | 61.8 (28%) | 61.8 (28%) | 61.8 (36%) |
| Share arising before delivery | 76% | 71% | 69% | 60% |
| Per year, 4-year vs 6-year life | 51 vs 38 (−26%) | 54 vs 41 (−24%) | 56 vs 42.5–43.5 (−22 to −24%) | 43 vs 34–35 (−19 to −21%) |
| Effect of 0.10 kg/kWh grid | −17% | −21% | −20% | −26% |
| Largest component | chips | chips | chips | display |

The battery is counted for manufacture only (6.2 kg), not delivery or disposal. The six-year ranges assume one or two replacement batteries. The last column shows the simplest outcome if the overlap in item 3 is confirmed; it is not yet a correction.

With the adapter correction, the use stage in the other categories becomes about 0.18 g Sb-eq, 1,106 MJ and 2.61 × 10^-6 disease incidence, and the totals 6.18, 3,046 and 12.20. The battery and chip corrections cannot be calculated for these categories from the study.

## Critical

### 1. Wrong headline result in the abstract
**Critical · confidence high** · Abstract, against Table 2 and §6
> "The climate change result is 240 kg CO2e."

Table 2 totals 204.0 and §6 says "about 204". It looks like swapped digits. The figure will change again with items 2, 3 and 5.

### 2. Adapter efficiency applied the wrong way round
**Critical · confidence high** · §1.5; carries into Table 2, §5, §6 and the abstract
> "An adapter efficiency of 88% was applied to obtain the electricity drawn from the socket. The result is 35.8 kWh per year at the device and 126 kWh at the socket over four years."

Socket energy cannot be lower than device energy. Four years at the device is 143.1 kWh, so the socket figure is 143.1 / 0.88 = **162.7 kWh**. The 126 is 143.1 × 0.88. Use-stage climate change is 61.8 kg CO2e, not 47.9, and the other use-stage results are about 29% higher than shown. Use electricity then exceeds every single component, including the chips (51.2), which affects the design priorities.

### 3. Processor, memory and storage chips may be counted twice
**Critical if confirmed · confidence medium** · §1.6 and Table 1
> "The populated mainboard is described by the board assembler's cradle-to-gate declaration for the mounted board. Processor, memory and storage chips are modelled from their total die area"

A declaration for a mounted board would normally include the chips on it, and the mass breakdown shows no separate memory or storage module. If they are included, they appear in both the board row (33.0) and the chip row (51.2). The largest-item finding and the first design recommendation would then fail.

Check before deleting the chip row. The chip estimate alone is larger than the declaration for the whole board, so either the declaration excludes these chips or one of the two sources is badly wrong. Ask the assembler for the component list and boundary, then state what was found. Also, "integrated circuits" in the abstract and §5.1 means only the die-area row, although the board presumably carries other circuits.

### 4. Unsupported comparative claim
**Critical · confidence high** · §6, last sentence
> "These results confirm that the Arc 14 is a low-impact product compared with conventional laptops of its class."

No other laptop is assessed or cited, and §1.1 says the study "includes no comparison". A published comparative assertion would need equivalent functional units and boundaries, sensitivity and uncertainty analysis, and a panel review (ISO 14044). Delete the sentence unless you do that work.

## Major

### 5. Replacement battery missing from the inventory
**Major · confidence high** · §1.2, §1.3, §1.5, Tables 1 and 2
> "The service partner replaces the battery once, in the third year"

> "The reference flow is one laptop with its adapter and packaging."

Table 1 holds one battery, the use stage (47.9 = 126 × 0.38) is electricity only, and §1.3 does not list maintenance. Add the spare's manufacture (about 6.2 kg CO2e), delivery and the old battery's end of life, in all four categories.

### 6. Six-year scenario ignores replacements
**Major · confidence high for the omission, medium that a second battery is needed** · §5.2, §6, abstract
> "raises use-phase electricity in proportion and leaves manufacturing unchanged"

A six-year life needs at least the replacement battery, and perhaps a second one or other repairs. Nothing shows that the laptop can serve six years (software support, performance, repair cover). "About a quarter" roughly holds after items 2 and 5 (22–24%) but weakens if item 3 is confirmed (19–21%).

### 7. The stated goal excludes publication
**Major · confidence high** · §1.1
> "it includes no comparison and is not intended for external communication"

A journal article is external communication. Restate the application and audience, then revisit the review and reporting requirements. Check also that you may publish supplier and bill-of-materials data.

### 8. Review is not adequate for publication
**Major · confidence medium** · §1.7
> "An independent reviewer from the company's quality department, who took no part in the work, reviewed the study."

An in-house reviewer may be enough for internal use. For external publication, ILCD calls for independent external review, and a panel if a comparison remains. No review scope, findings or statement is given.

### 9. ILCD decision context contradicts the goal
**Major · confidence high** · §1.1
> "The intended application is design decision support"

> "It is an internal, accounting-type study of one product"

In ILCD, "accounting" (Situation C) is descriptive. Guiding the design of a successor is micro-level decision support (Situation A). The situation determines the modelling rules, so state it and follow them.

### 10. Cut-off approach may not match ILCD, and is not tested
**Major · confidence medium** · §1.4
> "no credit is given for recovered materials"

> "these are sold to a recycler and leave the system without burden or credit"

The cut-off is applied consistently. However, for Situation A, ILCD as I recall it handles multifunctionality by subdivision and then substitution, not cut-off. The chips are sold, and are 0.53 of the 0.95 kg of plate (about 4.9 kg CO2e if valued at the plate factor). ISO 14044 also asks for a sensitivity analysis where other allocation procedures are reasonable. Justify the departure or change the method, and test the alternative either way. State the plate's recycled content and the ecoinvent system model. Substitution could also weaken the case for near-net-shape forming.

### 11. Design priorities are inconsistent and based on climate alone
**Major · confidence high** · §5.3 against §6; §1.1
> "The housing offers a second, smaller opportunity"

> "Design work should target chip area, the display and the mainboard"

§5.3 gives no action on the manufacture of the display (19%) or mainboard (16%) and presents the housing (5%) as the second lever; §6 then drops the housing. Component hotspots are given only for climate change, although four categories were selected. "Which choices matter most" is therefore answered for one of them.

### 12. Results cannot be reproduced
**Major · confidence high** · Table 1, §1.6, Table 2
> "Manufacturing inventory per laptop, with climate change factors."

> "The display is described by the panel supplier's declaration."

There are no flows or factors for the other three categories, so three result columns cannot be checked. Supplier declarations often report climate change only, so explain where the display and board values for the other categories come from. Also give:
- factor sources and dataset names;
- each declaration's boundary, year and method;
- the die-area split and yield assumption;
- how the contract manufacturer's data were allocated to this product.

### 13. No references
**Major · confidence high** · whole document
> "using literature data for wafer fabrication and packaging"

No literature is cited and there is no reference list, including for ILCD, EF 3.1 and ecoinvent. A journal article also needs to discuss earlier laptop LCAs.

## Moderate

### 14. One adapter efficiency for all power modes
**Moderate · confidence medium** · §1.5
> "An adapter efficiency of 88% was applied"

At 0.8 W, about 1% of a 65 W adapter's rating, efficiency is normally much lower than at working load. Sleep is 15% of device energy. As an illustration only, 50% efficiency in sleep would add about 19 kWh (7 kg CO2e) over four years. Measure at the socket if possible.

### 15. Transport mode missing
**Moderate · confidence high** · §2, Table 1
> "is shipped 9,500 km from the assembly plant to Lumera, which causes 4.3 kg CO2e"

This is 18.2 tkm, implying 0.24 kg CO2e/tkm, against 0.10 for the inbound truck. From general knowledge, that is far above usual sea-freight factors and well below usual air-freight factors. State modes, legs and factors. Also confirm that components really travel only by truck (2.9 tkm is about 1,200 km for the 2.45 kg of inputs).

### 16. End of life barely documented
**Moderate · confidence high** · §2
> "shredding and incineration of the plastic residue, and causes 1.2 kg CO2e"

Not given: inventory, collection rate, fate of the removed battery, display, boards and metals, treatment of adapter and packaging, or whether incineration recovers energy.

### 17. Narrow sensitivity analysis
**Moderate · confidence high** · §5.2
> "Because chip data are the least certain, the factor per die area was varied by ±50%"

§1.6 rates the mainboard "fair" too, but it is not tested. Neither are the display declaration, the use pattern (not measured, per §5.4) or the allocation choice. The ±50% is not justified and there is no uncertainty statement.

### 18. Completeness and consistency claims not shown
**Moderate · confidence medium** · §1.3, §5.4
> "The completeness check found the processes within the boundary covered to the stated cut-off, and the same modelling rules were applied across stages."

The first claim conflicts with item 5. The second is not demonstrated: the two supplier declarations may differ from your rules on boundary, allocation, electricity or capital goods. Describe both checks and report the screening behind the "less than 2%" for capital goods.

### 19. Smaller-memory advice may not keep the function equal
**Moderate · confidence medium** · §1.2, §5.3
> "making a smaller memory option the default would act on the largest single item"

The configuration is never stated and the functional unit sets no performance level. Less memory may not deliver the same function and could shorten useful life, against the longer-life advice. Die area is not split between processor, memory and storage, so the saving cannot be estimated.

## Minor

### 20. Category screening not reported
**Minor · confidence high** · §3
> "These four categories were selected after a screening of all EF 3.1 categories, in which they ranked highest for this product."

Show the ranking, the normalisation and weighting sets and the selection rule. Reviewers of electronics studies may ask about toxicity and water use.

### 21. Data quality scores not reported
**Minor · confidence high** · §1.6
> "good for the bill of materials and assembly, fair for the chips and the mainboard"

Give the scores, and rate the display, battery, adapter, transport, use and end-of-life data.

### 22. Use measurement and grid factors undocumented
**Minor · confidence high** · §1.5, Table 1
> "Power draw was measured on the device side of the adapter."

Give the number of units, configuration, brightness and workload. Give source and year for both grid factors (Lumera 0.38, Korvath 0.75), and say why they are held constant.

### 23. Possibly missing parts or processes
**Minor · confidence low** · Table 1, §2
> "Keyboard, fan, speakers and cables"

60 g looks light for these. No trackpad, heat sink, camera or housing surface treatment is named, and assembly shows electricity only (no consumables or scrap). The masses do add to 1.35 kg, so check how the bill of materials was grouped.

### 24. Items a journal is likely to expect
**Minor · confidence medium** · front and end matter
> "Quorvane Devices commissioned a life cycle assessment"

Add authors, affiliations, funding, competing interests and data availability. Say how the study relates to ISO 14040/14044, which it never mentions. Report the other three categories in the abstract.

## Checked and consistent

- Table 1 multiplications and total (the rounded rows add to 150.6, the unrounded values to 150.7).
- Table 2 column totals (climate change differs by 0.1 through rounding).
- Component mass of 1.35 kg and packed mass of 1.92 kg.
- Daily power arithmetic: 35.8 kWh a year at the device.
- §5.1 percentages and §5.2 arithmetic, using the study's own inputs.
- The capital-goods and network exclusions are stated and reasoned; I have not counted them as errors.
