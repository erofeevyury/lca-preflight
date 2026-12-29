# Pre-submission check: "Glass jar or carton for tomato passata"

**Seriousness:** *Critical* = a headline number or stated conclusion is wrong or unsupported. *Major* = materially weakens validity or reproducibility. *Moderate* = should be addressed. *Minor* = clarity or completeness.
**Confidence** (High / Medium / Low) is how sure I am that the point is a real problem.

## Summary

Fix these four first:

1. The Conclusions say about 60 % less climate impact; the results say 44 %.
2. The jar's distribution transport leaves out the weight of its packaging.
3. Only the carton filling line gets the hydropower electricity factor.
4. The claim about returnable jars was never modelled.

My recalculation of climate change, using your own factors (kg CO2e per functional unit):

| Case | Jar | Carton | Carton lower by |
|---|---|---|---|
| As drafted | 0.876 | 0.492 | 44 % |
| Jar transport corrected | 0.923 | 0.492 | 47 % |
| Transport corrected, 0.38 for all plant electricity | 0.923 | 0.522 | 43 % |
| Transport corrected, 0.02 for all plant electricity | 0.883 | 0.473 | 46 % |

The carton stays lower on climate change in all of these. The other four categories cannot be recalculated from the draft.

## Critical

### 1. The Conclusions contradict the results
**Where:** §7 · **Critical · High confidence**
> "the carton causes about 60 % less climate change impact than the glass jar"

The Abstract ("which is 44 % lower"), §5 and Tables 2–3 give 44 %. After the corrections in points 2 and 3 it is 43–46 %. Nothing supports 60 %.

### 2. Jar distribution transport omits the packaging
**Where:** Table 1; §3 "Transport" · **Critical · High confidence**
> `| Distribution of filled packs (tkm) | 0.808 | 0.897 | 0.10 |`
>
> "the mass moved is the gross mass of passata, primary and secondary packaging"

0.808 tkm is 1.01 kg of passata alone over 800 km. The jar's gross mass is 1.01 + 0.525 + 0.016 + 0.050 = 1.601 kg, giving **1.281 tkm** (0.128 kg CO2e, not 0.081). The carton figure does include packaging (1.122 kg, 0.897 tkm).

- Jar transport becomes 0.136 (not 0.089) and the jar total 0.923 (not 0.876).
- Update the Abstract, Tables 1–3, §5 and §6. The glass share in §6.1 falls from 45 % to about 43 %, and the doubled-distance jar result in §6.2 rises from 0.96 to about 1.05.
- If the same tkm fed the other impact categories, they are understated for the jar too.

### 3. Electricity is treated differently for the two packs
**Where:** Table 1; §3 "Tomatoes and processing" · **Critical · High confidence**
> `| Filling and heat treatment, electricity (kWh) | 0.061 | 0.083 | 0.38 (jar); 0.02 (carton) |`
>
> "It buys guarantees of origin from a hydropower producer that cover all of its electricity consumption."

Both filling lines and processing are in the same plant under the same certificates. Yet only carton filling gets 0.02; jar filling and all processing get 0.38. This favours the carton.

Choose one accounting approach, apply it to every plant process, and show the other as a sensitivity:

- **0.38 everywhere:** carton filling is 0.049 (not 0.019).
- **0.02 everywhere:** jar processing and filling fall to about 0.061 and 0.025; carton processing falls to about 0.063.

The totals are in the Summary table. Rerun the other categories as well; hydropower can matter for water use, depending on the dataset.

### 4. The returnable-jar conclusion has no analysis behind it
**Where:** §7, last sentence · **Critical · High confidence**
> "A returnable glass jar would not change this ranking, so the board does not need to examine a deposit scheme."

No returnable jar appears in the scope, inventory, results or sensitivity analysis. Glass production is over 40 % of the jar's climate result, so reuse is an obvious thing to test.

My rough bound: removing *all* glass production from the corrected jar leaves about 0.53 against 0.52 for the carton (0.49 against 0.47 with the hydropower factor), before washing and return transport. So the statement may well hold for climate change if weights, distances and secondary packaging stay the same. A real deposit system would change these, and nothing is shown for the other categories. Model it or delete the sentence.

## Major

### 5. The stated goal does not fit journal publication
**Where:** §2.1 · **Major · High confidence on the mismatch, Medium on how a journal will treat it**
> "The study is for internal use, no public claim is planned, and no conformity with a particular LCA standard is claimed."

Publishing makes the comparison and the product recommendation public. ISO 14044 requires extra steps for publicly disclosed comparative assertions, including a critical review by a panel of interested parties, sensitivity and uncertainty analysis, and a sufficiently comprehensive set of impact categories. Revise the goal and audience, and either meet these requirements or say clearly that you do not and why.

### 6. Small differences are reported as rankings, with no uncertainty analysis
**Where:** §5; Table 3 · **Major · High confidence**
> "It is also lower for acidification and freshwater eutrophication."
>
> `| Eutrophication, freshwater | g P eq | 0.21 | 0.19 |`
>
> `| Water use | m3 world eq | 0.19 | 0.20 |`

Gaps of about 5–10 % between two-digit values are weak grounds for "lower" or "higher", given manufacturer data, a grower survey and a kitchen test. The corrections in points 2 and 3 could also move them.

The water result depends on the residue assumption. If the carton retained 1 % like the jar, all carton results would fall by 2.9 %, and water use (about 0.194) would be practically equal to the jar's.

### 7. The sensitivity analysis is too narrow
**Where:** §6.2 · **Major · High confidence**
> "The ranking does not change in these cases."

- Only climate change is tested.
- Lowering cullet content can only make the jar worse, so it cannot challenge the ranking.
- Doubling distance penalises the heavier jar more once point 2 is fixed, so it cannot either.
- Not tested: electricity accounting, carton residue, end-of-life mix and method, allocation, secondary packaging.

### 8. The carton's production data cannot be assessed
**Where:** §3 "Packaging" · **Major · High confidence**
> "It is modelled with cradle-to-gate results supplied by its manufacturer; for climate change the value is 1.45 kg CO2e per kg of finished carton."

The draft does not say which method and version, year, system boundary, electricity accounting, allocation or recycling rules were used, whether the data were verified, or whether all five categories are covered. It also does not say whether paperboard CO2 uptake was deducted. If it was, this contradicts §2.4 ("CO2 taken up by tomatoes and paperboard is not deducted").

The climate ranking is not sensitive to this value: it would need to be about 11 instead of 1.45 to close the gap. The absolute carton result and the other categories remain uncheckable.

### 9. The agricultural and plant inventories are largely missing
**Where:** §3; Table 1 · **Major · High confidence that they are not reported**
> "A 2025 survey of 42 member growers gave fertiliser, water, diesel and electricity use per tonne of tomatoes delivered to the plant, including haulage."

- The survey results and yields are not given, only one climate factor (0.14).
- Field emissions (N2O, ammonia, nitrate, phosphorus) and their models are not mentioned, nor are pesticides. These can strongly affect climate change, acidification and eutrophication.
- The growing region is not stated, although water-scarcity results depend on it.
- The total number of growers, the share of supply covered and the averaging method are not given.
- The plant has no water, cleaning or sterilising agents, or wastewater flows, although water use and eutrophication are reported.

### 10. Non-climate results cannot be reproduced or explained
**Where:** Table 1; Table 3; §5 · **Major · High confidence**
> "the first mainly because more tomatoes are needed per kg of passata eaten and the second mainly because of the paperboard"

Table 1 has factors for climate change only, and there is no stage breakdown for the other four categories. A reader cannot check Table 3 or these two explanations. Add characterised factors or contribution tables, ideally as supplementary material.

### 11. The recommendation goes further than the study
**Where:** Abstract; §7 · **Major · Medium confidence**
> "We recommend introducing the carton for the 2027 season."

The results include trade-offs (water and land use), and no weighting is applied. Cost and consumer acceptance were not studied (§6.3 names the latter). Preferring the carton overall is a value judgement: state its basis, or limit the conclusion to the indicators assessed.

## Moderate

### 12. End of life is under-documented
**Where:** §3 "End of life"; §2.5 · **Moderate · High confidence**
> "are modelled with the regional treatment mix for that collection"
>
> "Trays, film and boxes are recycled."

- The region and the recycling, incineration and landfill shares are not given.
- Table 1 has no end-of-life flows or factors, so Table 2's 0.001 and 0.022 cannot be reproduced.
- The 76 % jar recycling rate has no source.
- 100 % recycling of film and cardboard is implausible, although the climate effect is probably small.
- Data quality is called "limited", yet no sensitivity is run. Recyclability is a stated concern (§1), so also test an alternative to the cut-off approach.

### 13. Excluded stages are not the same for both packs
**Where:** §2.3 · **Moderate · Medium confidence**
> "Retail, home storage and cooking are excluded because they are the same for both packs."

Transport from distribution centre to shop and on to the home depends on pack weight and shape. Jar breakage and pack damage also differ, although §1 notes that glass "is heavy and breaks". No losses in filling or distribution are reported for either pack.

### 14. Carton filling data come from a trial line
**Where:** §3; §2.5 · **Moderate · Medium confidence**
> "the carton line was installed on trial for the 2025 season"
>
> "Data quality is judged good for the plant"

Trial operation may not represent routine energy use or reject rates. Also explain how meter readings were split between processing and the two filling lines.

### 15. The residue test is not described
**Where:** §3 "Residue" · **Moderate · Medium confidence**
> "In a kitchen test with 60 households, on average 1 % of the contents stayed in an emptied jar and 4 % in an emptied carton."

Give the protocol (scraping, rinsing, cutting the carton open) and the spread of results. This sets the carton's reference flow.

### 16. The choice of impact categories is not justified
**Where:** §4 · **Moderate · Medium confidence**
> "EF 3.1 was used for climate change, acidification, freshwater eutrophication, water use and land use."

Particulate matter, fossil and mineral resource use, photochemical ozone formation and toxicity are absent without explanation. Some could matter when comparing glass and steel with a board–plastic–aluminium laminate.

### 17. Items a journal will expect are missing
**Where:** whole draft · **Moderate · High confidence that they are not in this file**
> "background datasets from the cut-off system model of ecoinvent 3.10 represent European production"

There is no reference list or comparison with earlier packaging LCAs, and no dataset names, software, authors, funding, competing-interest statement or data availability statement. The competing interest matters because this appears to be the cooperative's study of its own decision.

## Minor

| # | Where and quote | Problem | Confidence |
|---|---|---|---|
| 18 | §2.4: "divided according to revenue, which gives pomace 0.4 %" | Prices are not given and mass allocation is not tested (ISO 14044 asks for this when several methods are possible). It would lower both packs by about 0.014 kg CO2e, so the ranking is unaffected. | High |
| 19 | §3: "Processing takes 1.25 kg of tomatoes per kg of passata." | With 0.06 kg pomace, 0.19 kg is unaccounted for, presumably evaporated water. Close the mass balance. | Medium |
| 20 | Table 1 header: "kg CO2e per unit" | Say that these factors are before allocation; Table 2 applies the 0.996 factor to cultivation and processing. | High |
| 21 | §3: "Secondary packaging is a cardboard tray with shrink film for jars and a cardboard box for cartons." | Masses per pack, material split and the source of the 1.00 and 0.90 factors are missing. Inbound transport of these materials is not listed. | Medium |
| 22 | §3: "All transport is by articulated lorry." | Load factors are not given, and empty jars are likely to be limited by volume rather than weight. The sources of the 800 km and other distances are also not given. | Medium |
| 23 | §6.3: "both packs protect the passata for longer than it normally takes to sell and use it" | No shelf-life or turnover data support this. | Medium |

## What checked out

- Reference flows and pack counts (the carton's unrounded 1.042 kg is given as 1.04).
- Tomato, energy and packaging quantities, and empty-pack transport.
- Table 2 follows arithmetically from Table 1 (the transport error in point 2 is in the Table 1 input). I could not check the end-of-life row. The carton's rounded rows add to 0.491 against a total of 0.492; this is rounding only.
- The 44 %, 45 %, 37 % and "about a fifth" figures, and the three sensitivity calculations, are arithmetically consistent with the drafted inputs.

## Limits of this check

- I used only the draft. I did not verify emission factors, ecoinvent or manufacturer data, or EF 3.1 calculations.
- The ISO 14044 points come from my background knowledge; check the clause wording before citing it.
- The recalculated figures are for orientation. Please rerun your model for the final values.
