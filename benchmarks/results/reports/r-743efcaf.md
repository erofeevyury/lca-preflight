# Pre-submission check: "Compostable or polyethylene carrier bags?"

## The main point

Two errors in the climate calculation can be corrected from your own figures. One credits biogenic carbon that is never released (problem 1); the other leaves film scrap out of the LDPE input (problem 3). A very small third fix is in problem 14.

| kg CO2e per 1,000 trips | LDPE | Compostable | Compostable lower by |
|---|---|---|---|
| As drafted | 103.1 | 84.0 | 18.5 % |
| Biogenic carbon corrected only | 103.1 | 99.4 | 3.6 % |
| Problems 1, 3 and 14 corrected | 105.8 | 99.5 | 6.0 % |

The compostable bag is also worse in four of your seven categories. The claim of overall environmental preference is therefore not supported.

**Severity:** *Critical* = changes a headline conclusion. *Major* = affects validity, verifiability or ISO conformity. *Moderate* = should be fixed. *Minor* = small effect.
**Confidence:** *High* = follows from the draft's own words and numbers. *Medium* or *Low* = depends on my background knowledge or on how the text is read.

ISO clause numbers, database release dates and legal references below are from memory (ISO 14044:2006). Please verify them before relying on them.

---

## Critical

### 1. Biogenic carbon uptake is credited, but its release is not counted
**Critical · High**
**Where:** §2.4; §3 "Materials"; Table 1
**Words:** "Biogenic CO2 uptake and biogenic CO2 releases are both excluded from the climate change results (0/0 approach)" and "The supplier's climate change result, 1.74 kg CO2e per kg, includes a deduction of 0.67 kg CO2 per kg for the carbon taken up by the maize"

The supplier value is used with the uptake deducted, against your stated rule. The releases are indeed left out: the incineration factor of 1.39 matches the fossil carbon in PBAT alone.

**Effect:** the compound factor should be 2.41 under 0/0. This adds 15.4 kg CO2e (22.99 kg × 0.67) to the compostable bag. A consistent −1/+1 treatment gives nearly the same total unless you can show that carbon stays stored (for example in landfill).

**Carries into:** Abstract, Tables 1–3, §6.1, all of §6.2 including the Monte Carlo result, and §7.

### 2. The overall superiority claim contradicts Table 3
**Critical · High**
**Where:** §7; last sentence of the Abstract
**Words:** "Over the life cycle it is the environmentally preferable option, and Quillfield Markets can present it to its customers as the better choice for the environment." / "Introduction of the compostable bag is recommended."

| Category where compostable is worse | Compostable relative to LDPE |
|---|---|
| Acidification | +37 % |
| Freshwater eutrophication | 2.9 times |
| Land use | 7.0 times |
| Water use | 2.2 times |

No weighting was applied, so nothing justifies ranking climate and fossil resources above these. ISO 14044 (4.4.5) does not allow weighting in public comparative assertions, and says LCIA alone cannot be the basis for a claim of overall environmental superiority. §7 also omits all four trade-offs.

This matters especially for the posters. ISO 14021 rejects vague claims of environmental benefit. If you are in the EU, also check Directive (EU) 2024/825 on generic environmental claims.

**Fix:** state results category by category, with the trade-offs, and drop "environmentally preferable" and "better choice for the environment".

---

## Major

### 3. The LDPE mass balance does not close
**Major · High**
**Where:** Table 1; §3 "Film production"
**Words:** "Granulate or compound input (kg) | 22.0" and "Film scrap amounts to 5 % of the granulate or compound input for both materials"

22.0 kg of input minus 1.10 kg of scrap leaves 20.9 kg, but 22.0 kg of film is delivered as bags. The compostable column is correct (21.84 / 0.95 = 22.99). The LDPE input should be 23.16 kg and the scrap 1.16 kg.

**Effect:** LDPE rises by about 2.7 kg CO2e, to 105.8 (granulate, scrap incineration and transport, which becomes about 16.75 tkm). Its other six category results are presumably understated too. This error works against the compostable bag, the opposite direction to problem 1.

### 4. The Abstract's percentage is wrong
**Major · High**
**Where:** Abstract; compare §7
**Words:** "a 27 % lower climate change impact" against "about 19 % lower"

(103.1 − 84.0) / 103.1 = 18.5 %. No table supports 27 %. Both figures need replacing after problems 1 and 3.

### 5. The end-of-life model cannot be checked and may be wrong
**Major · High** that information is missing; **Medium** that something is wrong
**Where:** §3 "End of life"; Table 1; Table 2
**Words:** "End-of-life routes for both bags follow the Varda region's household waste statistics for 2024." and "route-weighted"

This stage is 40 % and 35 % of the climate totals, yet there are no route shares, factors per route, degradation assumptions or landfill methane figures.

- The implied LDPE burden is 1.89 kg CO2e/kg, about 60 % of its incineration factor (3.14). The compostable burden is 1.36, about 97 % of its factor (1.39). Please show why.
- The phrase "routes for both bags" could mean identical shares. LDPE cannot be composted, and compostable film would not normally be recycled with polyethylene.
- Statistics for 2024 may not describe what happens to this new bag. Do local composting plants accept it, or screen it out and incinerate it?
- Fossil carbon from PBAT that degrades in composting must be counted as CO2.
- No compostability standard or certificate (for example EN 13432) is named.
- §7 recommends "clear information on how to dispose of it" without saying what the advice would be or whether it matches the modelled routes.

### 6. Sensitivity and uncertainty analyses miss the decisive assumptions
**Major · High**
**Where:** §6.2
**Words:** "The ranking for climate change does not change in any case." and "lower climate change result for the compostable bag in 93 % of runs"

- **Climate only.** For public comparative assertions, ISO 14044 (4.4.5) requires sensitivity and uncertainty analysis; the other six categories have neither.
- **Replacement rate untested.** The climate ranking flips at about 28 extra bags per 100 trips as drafted, but about 8 with problem 1 corrected (about 11 with problems 1, 3 and 14). The observed value is 4, from one short trial. These thresholds assume all compostable burdens scale with the number of bags.
- **End-of-life method untested.** ISO 14044 (4.3.4.1) asks for a sensitivity analysis where other allocation approaches could apply. Energy credits would probably favour LDPE, whose heating value is roughly twice that of the blend. This *could* reverse the corrected ranking (**Medium–Low**; needs calculation).
- **Also untested:** composting and landfill assumptions and the supplier data.
- **Monte Carlo.** It must be rerun, and the 93 % should fall markedly. Say whether shared processes were sampled jointly for the two bags and which parameters were varied.

With problems 1, 3 and 14 corrected, your three existing cases still favour the compostable bag (LDPE vs compostable):

| Case | kg CO2e |
|---|---|
| All incineration | 133.4 vs 100.3 |
| Electricity at 0.10 kg CO2e/kWh | 99.9 vs 92.9 |
| Supply distance doubled | each rises by about 1.5–1.6 |

### 7. The compostable material data are undocumented and not equivalent to the LDPE data
**Major · High** that documentation is missing
**Where:** §3 "Materials"; §2.5
**Words:** "The compostable compound is modelled with the supplier's cradle-to-gate inventory."

LDPE uses ecoinvent; the compound uses supplier data with no stated year, geography, background database, system model, allocation or verification. Problem 1 shows the methods differ. ISO 14044 (4.2.3.7) requires comparable data quality and method, or a report of the differences.

- Say whether you ran the inventory through EF 3.1 or inserted the supplier's own result.
- The 0.67 deduction equals what you get if the whole 30 % "thermoplastic maize starch" is starch, plus the PLA. Thermoplastic starch normally contains a plasticiser, so confirm the recipe and the plasticiser's origin (**Medium**).
- Even the gross value of 2.41 kg CO2e/kg looks low to me for a compound that is 60 % PBAT. Compare it with independent data (**Low**).

### 8. ISO reporting for a public comparative assertion is incomplete
**Major · High** that these are absent from the file I read
**Where:** Abstract; §2.1; §2.5; §6
**Words:** "carried out according to ISO 14040 and ISO 14044" and "Completeness, sensitivity and consistency checks were carried out"

Missing (see 4.2.3.6, 5.2 and 5.3):
- results of the completeness and consistency checks;
- assessment of precision, completeness, representativeness, consistency, reproducibility and uncertainty of the data ("judged to be good" has no evidence behind it);
- evaluation of whether the two systems are equivalent in data quality and method (the load test covers function only);
- justification of the indicators, including their international acceptance;
- evaluation of whether the differences are significant (for example 0.31 vs 0.27 for photochemical ozone formation);
- the practitioner's name and the report date (the commissioner is only implied);
- reviewers' names, the panel statement and your responses. The draft says these are "attached", but they were not in the file.

Once the numbers and conclusions change, the panel should review the study again.

### 9. No references or journal declarations
**Major · High**
**Where:** whole manuscript; §1
**Words:** "published comparisons disagree, largely because of differences in end-of-life assumptions and in the treatment of biogenic carbon"

There is no reference list and no comparison of your results with published ones. Data sources, methods and standards are not formally cited. The file also lacks authors, affiliations, funding, competing interests and a data availability statement.

---

## Moderate

### 10. Impact categories are omitted without real justification
**Moderate to Major · Medium**
**Where:** §4
**Words:** "Seven categories judged relevant for fossil and bio-based films were selected in agreement with the review panel"

Nine of the 16 EF 3.1 categories are left out, including particulate matter, marine and terrestrial eutrophication, and ecotoxicity. These are often important for crop-based materials, so omitting them may favour the compostable bag. Panel agreement is not itself a justification. Report all 16, or justify each exclusion with screening results.

### 11. The replacement-bag trial is barely described
**Moderate · High**
**Where:** §2.2; §3 "Replacement bags"
**Words:** "compostable bags tore at the checkout and had to be replaced more often than LDPE bags; the observed difference was 4 bags per 100 trips"

Give the dates, number of trips, replacement rate for each bag and uncertainty. Only checkout failures are reported, not failures on the way home. The LDPE reference flow of exactly 1,000 assumes no LDPE replacements; if there were any, include each bag's own rate. Name the load and drop test.

### 12. Cut-off rule uses mass only
**Moderate · High**
**Where:** §2.4
**Words:** "Every flow of 1 % or more of the mass input of a process was included."

ISO 14044 (4.2.3.3.3) also calls for energy and environmental significance, particularly for public comparisons. State what was excluded and its cumulative share. Relatedly, "Capital goods are excluded" needs a reason and a note on how they were removed from the background data (**Medium**).

### 13. Most results cannot be reproduced
**Moderate · High**
**Where:** §3; Table 1; Table 3

Table 1 supports the climate figures for materials, production and transport only. Add:
- dataset names and geographies;
- the source of the 0.46 electricity factor and the 0.16 transport factor;
- the inventory and stage contributions for the other six categories;
- any direct emissions at the plant, such as solvents from printing.

---

## Minor

### 14. Ink and boxes are not scaled to 1,040 bags
**Minor · High**
**Where:** Table 1
**Words:** "Printing ink (kg) | 0.20 | 0.20" and "Corrugated shipping boxes (kg) | 1.20 | 1.20"

For 4 % more bags the compostable values should be about 0.21 and 1.25 kg (about +0.07 kg CO2e), unless there is a reason they are equal.

### 15. The background database may not be the most recent
**Minor · Medium**
**Where:** §2.5
**Words:** "be the most recent available" and "ecoinvent 3.10"

ecoinvent 3.11 was released in late 2024 and, I believe, 3.12 in late 2025. Update, or explain why 3.10 was kept.

### 16. A stage total does not add up as printed
**Minor · High**
**Where:** Table 2, compostable column
**Words:** "Total | 103.1 | 84.0"

The printed compostable stages sum to 84.1. This is rounding only (unrounded: 84.01); add a footnote.

---

## What checked out

- The reference flow masses, and the tonne-kilometres for the Table 1 inputs as given.
- The material, production and transport values in Table 2, from the Table 1 inputs as given.
- The percentages in §6.1.
- The arithmetic of the three sensitivity cases, as drafted.
- The incineration factors, which agree with the carbon content of the materials.
- The reasons for leaving out consumer travel and bin-liner reuse.

**Not checkable from the draft:** the end-of-life values, the six non-climate results, the supplier's data, the Monte Carlo run and the critical review documents.
