# Pre-submission check: "Glass jar or carton for tomato passata"

## Summary

Fix these four first:

1. The jar's distribution transport leaves out the jar, lid and tray (item 1).
2. Carton filling electricity is counted as hydropower, all other plant electricity at 0.38 kg CO2e/kWh (item 2).
3. The Conclusions say "about 60 % less"; the results give 44 % (item 3).
4. The claim about returnable jars has no analysis behind it (item 4).

The climate change ranking survives the corrections to items 1 and 2:

| Climate change, kg CO2e per functional unit | Jar | Carton | Carton lower by |
|---|---|---|---|
| As reported | 0.876 | 0.492 | 44 % |
| Distribution corrected, all plant electricity at 0.38 | 0.923 | 0.522 | 43 % |
| Distribution corrected, all plant electricity at 0.02 | 0.883 | 0.473 | 46 % |

On the 0.38 basis, the other derived figures become:

- **Section 6.1:** glass is 43 % of the jar total (not 45 %); cultivation is 35 % of the carton total (not 37 %).
- **Section 6.2, doubled distance:** jar 1.05 and carton 0.61 (not 0.96 and 0.58).
- **Section 6.2, other tests:** 40 % cullet gives a jar total of 0.98 (not 0.93); the carton value +20 % gives 0.53 (not 0.50).

**Severity:** *Critical* = a reported number or stated conclusion is wrong or unsupported. *Major* = could change results or their reading, or a reviewer is likely to insist on it. *Minor* = small effect or clarity. **Certainty** is how sure I am that the problem is real.

## A. Errors and inconsistencies

### 1. Jar distribution omits the packaging mass
**Critical · certainty high**

- **Where:** Section 3 (Transport), Tables 1 and 2, Section 6.2
- **Quote:** "the mass moved is the gross mass of passata, primary and secondary packaging"; Table 1, distribution: "0.808" (jar), "0.897" (carton)
- **Problem:** The jar's gross mass is 1.01 + 0.525 + 0.016 + 0.050 = 1.601 kg, or 1.281 tkm over 800 km. The figure of 0.808 tkm is the passata alone. The carton figure does include packaging, which is why the much heavier jar appears to need less transport. Jar transport should be 0.136 kg CO2e, not 0.089, and the jar total 0.923, not 0.876. Recheck the jar's other four results in Table 3 for the same error.

### 2. Plant electricity is accounted in two different ways
**Critical · certainty high**

- **Where:** Section 3 (Tomatoes and processing), Table 1, Table 2
- **Quote:** "It buys guarantees of origin from a hydropower producer that cover all of its electricity consumption." Table 1, filling electricity: "0.38 (jar); 0.02 (carton)"
- **Problem:** Both lines are in the same plant under the same purchase. Only carton filling gets the low factor; jar filling and all processing electricity use 0.38. Apply one basis to all plant electricity, name the datasets, and show the other basis as a sensitivity. On the 0.38 basis the carton is currently 0.030 kg CO2e too low.
- **Other categories:** Check which electricity dataset was used there too. The carton's eutrophication lead is only 0.02 g P eq, and grid and hydro datasets can differ considerably in eutrophication and water use (certainty low; I have not seen your datasets).

### 3. Conclusions contradict the results
**Critical · certainty high**

- **Where:** Section 7
- **Quote:** "the carton causes about 60 % less climate change impact than the glass jar"
- **Problem:** 1 − 0.492/0.876 = 44 %, as in the Abstract and Section 5. The corrected values give 43–46 %.

### 4. The returnable-jar claim is unsupported
**Critical · certainty high that it is unsupported**

- **Where:** Section 7
- **Quote:** "A returnable glass jar would not change this ranking, so the board does not need to examine a deposit scheme."
- **Problem:** No returnable scenario appears anywhere: no number of trips, washing, return transport, jar weight or crates.
- **What your numbers suggest:** With glass production set to zero, the jar is 0.482 as reported, *below* the carton's 0.492. After items 1 and 2 it is 0.530 against 0.522 (0.38 basis) or 0.489 against 0.473 (0.02 basis). So the climate ranking may well hold, but the margin before washing and return is small, and reuse can also change the tray, jar weight and distances. For the other categories nothing is shown; freshwater eutrophication (0.21 vs 0.19) could plausibly reverse.
- **Fix:** Model the scenario or delete the sentence.

### 5. The stated purpose conflicts with journal submission
**Major · certainty high on the conflict, medium on what reviewers will require**

- **Where:** Section 2.1
- **Quote:** "The study is for internal use, no public claim is planned, and no conformity with a particular LCA standard is claimed."
- **Problem:** Publication makes this a public comparison of two products. ISO 14044 asks for more in that case, including a critical review by a panel and sensitivity and uncertainty analyses. Restate the goal and audience, and decide on conformity and review. The advice addressed to the board (Section 7) also needs reframing for journal readers.

## B. Method

### 6. Carton production cannot be checked
**Major · certainty high**

- **Where:** Section 3 (Packaging), Section 2.5
- **Quote:** "It is modelled with cradle-to-gate results supplied by its manufacturer"
- **Problem:** No method, database, EF version, electricity basis, biogenic carbon rule, recycling rule, year or verification is given. Only the climate value is reported, and Section 2.5 does not rate these results. If 1.45 is net of CO2 uptake, it conflicts with Section 2.4 and could understate the carton by about 0.05 kg CO2e per unit (my estimate, assuming paperboard is about 45 % carbon).
- **Effect:** The climate ranking does not hinge on this (the factor would need to be about 11 kg CO2e/kg to close the gap), but the size of the difference and the other categories might. Cross-check with your own model built from the 72/23/5 % composition.

### 7. Trial-line data treated as representative
**Major · certainty medium**

- **Where:** Sections 2.5 and 3
- **Quote:** "the carton line was installed on trial for the 2025 season"; "Data quality is judged good for the plant"
- **Problem:** Energy use, rejects and product losses on a trial line may differ from routine operation in 2027. This is not discussed. It is also not said how meter readings were split between processing and the two lines, or whether packaging rejects and filling losses are included.

### 8. Sensitivity analysis misses important uncertainties
**Major · certainty high**

- **Where:** Section 6.2
- **Quote:** "The ranking does not change in these cases."
- **Problem:** There are only three single-parameter tests, all for climate change. Electricity basis, carton end of life (rated "limited" in 2.5), residue rates, trial-line energy, cultivation data, recycling method and allocation are untested. There is no uncertainty analysis.

### 9. Small differences are reported as rankings
**Major · certainty medium**

- **Where:** Abstract, Table 3, Sections 5 and 7
- **Quote:** "The carton is also lower for acidification and freshwater eutrophication, but higher for water use and land use."
- **Problem:** Eutrophication (0.19 vs 0.21) and water use (0.20 vs 0.19) differ little, and neither is tested. Do not claim a ranking for them without an uncertainty analysis. The explanation "mainly because more tomatoes are needed" (Section 5) cannot be checked: tomato demand differs by only 2.9 %, and no contributions are shown.

### 10. Impact categories are chosen without a reason
**Major · certainty medium**

- **Where:** Section 4
- **Quote:** "EF 3.1 was used for climate change, acidification, freshwater eutrophication, water use and land use."
- **Problem:** EF 3.1 has 16 categories. Particulate matter, resource use (fossil; minerals and metals) and photochemical ozone formation are obvious candidates for glass versus an aluminium-containing carton. Justify the selection or report all of them.

### 11. The reason given for the system boundary does not fully hold
**Minor · certainty high on transport, low on home waste**

- **Where:** Section 2.3
- **Quote:** "Retail, home storage and cooking are excluded because they are the same for both packs."
- **Problem:** Onward transport to shops and homes depends on mass (1.60 vs 1.12 kg per unit), so leaving it out favours the jar. Breakage is not modelled although the Introduction says glass "is heavy and breaks". Waste of opened product may differ if the carton cannot be reclosed.

### 12. The recommendation goes beyond the analysis
**Minor · certainty medium**

- **Where:** Abstract, Sections 4 and 7
- **Quote:** "We recommend introducing the carton for the 2027 season."; "No normalisation or weighting was applied."
- **Problem:** With trade-offs in water and land use, the recommendation implies that climate change counts most. State that judgement, and say that cost and acceptance are outside the analysis.

### 13. Allocation is not tested
**Minor · certainty high**

- **Where:** Section 2.4
- **Quote:** "which gives pomace 0.4 %"
- **Problem:** The prices are not given, so the share cannot be checked. Economic allocation is defensible, but add a mass-allocation sensitivity; it would lower each total by only about 0.014 kg CO2e.

## C. Missing information

### 14. Cultivation inventory
**Major · certainty high**

- **Where:** Section 3
- **Quote:** "A 2025 survey of 42 member growers gave fertiliser, water, diesel and electricity use per tonne of tomatoes"
- **Problem:** None of these values is reported, only the factor 0.14. It is not said whether field emissions (N2O, ammonia, nitrate, phosphorus), pesticides, seedlings and farm plastics are included, how many growers there are in total, or how the average was weighted. This is the largest stage for the carton.

### 15. End of life
**Major · certainty high**

- **Where:** Sections 1 and 3, Tables 1 and 2
- **Quote:** "modelled with the regional treatment mix for that collection"
- **Problem:** The mix (recycling, incineration, landfill) and its factors are missing, as is any end-of-life row in Table 1. Treatment of energy recovery and landfill methane is not stated. The 76 % glass and lid recycling rate has no source, and "Trays, film and boxes are recycled" assumes 100 %. The members' concern that the carton "is harder to recycle" is never answered.

### 16. Sources and traceability
**Major · certainty high**

- **Where:** Tables 1 and 3
- **Quote:** "kg CO2e per unit"
- **Problem:** No dataset or source is named for any factor. There are no inventory data or stage contributions for the four non-climate categories. The secondary packaging masses are not derived (packs per tray or box). The results cannot be reproduced.

### 17. Location
**Major · certainty high that it is missing, low on the water value**

- **Where:** Sections 3 and 6.3
- **Quote:** "the current sales regions"
- **Problem:** The country or region of farms, plant and markets is never stated, although it drives the grid factor, water scarcity and end of life. Also check water use: 0.19–0.20 m3 world eq looks low if the tomatoes are irrigated in a dry region. Confirm that regional water scarcity factors were applied. The value could be right for a water-rich region.

### 18. Household test
**Minor · certainty high**

- **Where:** Section 3 (Residue)
- **Quote:** "In a kitchen test with 60 households"
- **Problem:** How packs were emptied and measured (rinsing allowed or not), how households were chosen and the spread of results are not given.

### 19. Items a journal will expect
**Major · certainty high that they are absent from this draft**

- **Where:** Whole manuscript
- **Quote:** "for the Valdora growers' cooperative" (title), relevant to competing interests
- **Problem:** There are no references (not even for ecoinvent or EF), no literature review or comparison with earlier packaging studies, no statement of novelty, and no funding, competing interest, data availability or software statements. Add ethics or consent information for the grower survey and household test as the journal requires.

## D. Small points

| No. | Where and quote | Problem | Severity / certainty |
|---|---|---|---|
| 20 | 2.2: "1.04 kg filled into cartons" | 1/(1 − 0.04) = 1.042 kg. The effect is below 0.001 kg CO2e. | Minor / high |
| 21 | 2.3: "salt, citric acid and jar labels, each below 0.5 % of the product mass" | Labels are left out for jars, while carton printing is presumably in the supplier's value. Mass is also the only cut-off criterion. | Minor / medium |
| 22 | 3: "All transport is by articulated lorry." | Empty jars probably fill a lorry by volume before weight, so a per-tkm factor may understate their transport. Load assumptions and transport of secondary packaging are not stated. | Minor / low |
| 23 | 6.3: "both packs protect the passata for longer than it normally takes to sell and use it" | No shelf life or turnover data support this. | Minor / medium |

## What I checked and found consistent

- Pack numbers and packaging masses; tomato, energy and empty-pack transport quantities; carton distribution transport.
- Table 2 calculations from the reported inputs. The rounded carton rows add to 0.491 rather than 0.492, which is only rounding.
- The climate row of Table 3 matches Table 2, and the 0.4 % allocation is applied to cultivation and processing.
- The 44 %, 45 % and 37 % figures and the Section 6.2 arithmetic are correct on the reported inputs.

## Limits of this check

I worked only from the draft. I did not verify emission factors against ecoinvent or supplier data, and could not recalculate the four non-climate categories. Points about ISO 14044, likely impact drivers and water values come from my general knowledge and should be confirmed.
