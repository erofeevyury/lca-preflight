# Pre-submission check: "Porcelain tile or vinyl plank?"

## Main finding

Table 2 contains two calculation errors, and **either one alone reverses the ranking**. With both corrected, tile is 22.6 and vinyl 49.8 kg CO2e per m2. Tile is then 55% lower than vinyl, so the recommendation in §6 does not stand.

| Stage (kg CO2e per m2, 50 years) | Tile, draft | Tile, corrected | Vinyl, draft | Vinyl, corrected |
|---|---|---|---|---|
| Manufacture and packaging | 35.6 | **13.5** | 25.9 | 25.9 |
| Transport to site | 2.9 | 2.9 | 1.8 | 1.8 |
| Installation materials | 2.7 | 2.7 | 1.2 | **3.0** |
| Cleaning (cannot be checked) | 3.2 | 3.2 | 5.0 | 5.0 |
| Removal and disposal | 0.3 | 0.3 | 5.6 | **14.1** |
| **Total** | **44.7** | **22.6** | **39.6** | **49.8** |

**Severity:** *Critical* changes the results or conclusion. *Major* undermines a main claim or the validity of the comparison. *Moderate* should be fixed but is unlikely by itself to change the corrected ranking. *Minor* is reporting or completeness.

## A. Numerical errors and contradictions

### 1. Tile gas emissions are 3.6 times too high
**Critical. Certain.**
**Where:** §2 (Table 1 and the text below it), Table 2, §5.1.
**Quote:** "Natural gas for spray drying, drying and firing | MJ | 125"; "0.245 kg CO2e per kWh"; "30.6 kg CO2e or 69% of the total".

The amount in MJ was multiplied by the factor per kWh (125 × 0.245 = 30.6). The correct value is 125 / 3.6 × 0.245 = **8.5 kg CO2e**.

The MJ unit itself looks right. 125 kWh would be 450 MJ, which is more than the 340 MJ of fossil resource use that Table 3 gives for the whole tile system. Please still confirm it against the plant records.

### 2. Vinyl installation materials and disposal are counted once, not 2.5 times
**Critical. Certain.**
**Where:** Table 2, vinyl column. It contradicts §1.2 and §1.3.
**Quote:** "Each vinyl installation consists of new planks, adhesive and a levelling compound, and each floor is removed and disposed of at the end of its life."; Table 2 values "1.2" and "5.6".

1.2 and 5.6 are the values for a single installation (1.185 and 5.632). Manufacture and transport were multiplied by 2.5, but these two stages were not. They should be 3.0 and 14.1.

### 3. The service-life sensitivity repeats error 2
**Major. Certain.**
**Where:** §5.2.
**Quote:** "the vinyl result becomes 48.8 or 34.0 kg CO2e".

Both values come out exactly if installation materials and disposal are counted once, whatever the number of installations. The correct values are **64.7** (15 years) and **40.8** (25 years).

The tile transport and grid results are consistent with the draft's base but inherit error 1. "43.2" becomes 21.1, and "43.2 and 46.2" becomes 21.1 and 24.1.

### 4. The robustness claim contradicts your own sensitivity result
**Major. Certain.**
**Where:** §6.
**Quote:** "This advantage holds across the range of vinyl service lives examined."

This is false even before any correction: at 15 years the draft gives vinyl 48.8, above tile's 44.7. On the draft's method the ranking flips at about 17 years. With errors 1 and 2 fixed, vinyl would need to last about as long as the whole 50-year period to match tile, other things unchanged.

### 5. The stated saving does not match the results
**Major. Certain.**
**Where:** §6.
**Quote:** "with a saving of about 14 kg CO2e per m2".

Table 2 gives 44.7 − 39.6 = 5.1 kg, which matches the abstract's "11% lower". After correction the difference is 27.2 kg in favour of tile.

## B. Methodological problems

### 6. Journal publication conflicts with the stated goal, and the review is not sufficient for it
**Major. Certain about the conflict; high confidence about the review requirement.**
**Where:** §1.1, §1.6.
**Quote:** "The results are not intended for public disclosure."; "An independent reviewer in the cooperative's engineering department".

Publication would disclose a comparison of two products with a recommendation. For public comparative assertions, ISO 14044 requires review by a panel of interested parties (normally at least three members), and ILCD requires an external panel review. One reviewer inside the cooperative, which owns the decision, does not meet this. No review comments or responses are reported.

**To fix:** revise the goal, get permission from the cooperative and data providers, and either arrange a panel review or state that there has been none.

### 7. End-of-life modelling does not match the claimed ILCD approach
**Major. Fairly high confidence.**
**Where:** Abstract, §1.1, §1.4.
**Quote:** "follows the ILCD Handbook"; "A cut-off approach is used."; "for which no credit is taken".

For micro-level decision support (ILCD Situation A), the Handbook specifies attributional modelling that handles multifunctionality, including energy recovery, by subdivision or system expansion/substitution in preference to allocation. A cut-off with no credit departs from this. The draft also does not say which ILCD situation applies.

Adding a credit would favour vinyl. My rough estimate is 5 to 10 kg CO2e over 50 years, assuming about 15 MJ/kg of plank, typical recovery efficiencies, and heat or power that displaces gas or grid electricity. That would not close the corrected 27 kg gap.

**To fix:** apply substitution and show cut-off as a sensitivity, or justify cut-off and qualify the ILCD claim.

### 8. Service lives are weakly supported, and the tile's is never tested
**Major. High confidence.**
**Where:** §1.2, §5.2, §5.4.
**Quote:** "service lives were taken from the producers' declarations: 50 years for the tile and 20 years for the vinyl".

Declared technical life is not the same as time to replacement in rented flats, where kitchen refits, damage or tenant turnover may come first. You note that the cooperative does refurbish between some tenancies. The tile's 50 years equals the whole study period, so any shorter life adds further tile production.

With a 25-year tile life, corrected tile is 41.9. Vinyl is 49.8 at 20 years but 40.8 at 25 years, so the ranking can depend on this. §5.4 does not list it as a limitation.

**To fix:** vary both lives, separately and together, and support them with cooperative or literature data.

### 9. Fractional installations favour vinyl
**Moderate. Medium-high confidence; this is a defensible choice that needs testing.**
**Where:** §1.2.
**Quote:** "so that the unused half of the third floor is not charged to the period".

The third floor is made and laid in full at year 40. Building LCA convention (EN 15978) generally rounds replacements up to whole numbers, with judgement allowed for short remaining periods. Three installations give 58.7 corrected. Even on the draft's otherwise unchanged method they give 45.1, above tile's 44.7. Report both cases.

### 10. Sensitivity analysis is narrow, and there is no uncertainty analysis
**Moderate. High confidence.**
**Where:** §5.2.
**Quote:** "Halving the tile transport distance lowers the tile result to 43.2 kg CO2e."

Only vinyl service life, tile transport and the tile plant's grid factor are varied. Missing are tile gas use, the plank factor, the incineration factor, end-of-life credit, tile service life, whole installations, cleaning and vinyl transport. A public comparison also needs an uncertainty assessment.

### 11. Comparability of the two data sets is asserted, not shown
**Moderate. Medium-high confidence.**
**Where:** §1.3, §1.5, §5.4.
**Quote:** "The same system boundary, reference year and allocation rules were applied to both floors".

The tile is built from plant records and ecoinvent data. Plank manufacture is a single factor (2.32), apparently from a producer's declaration, with no stated modules, allocation rules, background database or treatment of capital goods. §1.3 says "Capital goods are excluded", but ecoinvent datasets normally include infrastructure, so say whether and how it was removed on both sides. Error 2 also shows that the boundary was not applied as described.

### 12. Choice of impact categories is not justified
**Moderate. High confidence.**
**Where:** §3.
**Quote:** "Climate change (GWP100), fossil resource use, acidification and water use".

These are 4 of the 16 EF 3.1 categories, with no reason for the selection. Particulate matter, ozone depletion, toxicity and mineral resource use could matter for these materials. A public comparison needs a justified, sufficiently comprehensive set.

### 13. Functional equivalence is only partly established
**Minor, or Moderate if an extra layer is needed. Low-medium confidence.**
**Where:** §1.2.
**Quote:** "meet the cooperative's slip and wear requirements".

In apartment blocks, impact sound insulation and water resistance in kitchens may also apply. If either floor needs an underlay or membrane to meet them, it belongs in the inventory. State the requirements and classes.

### 14. Timing and future technology are not discussed
**Minor. Medium confidence.**
**Where:** §1.1, §5.4.
**Quote:** "target to reduce the climate impact of its investments".

Replacements at years 20 and 40 assume today's production and disposal. The target's time horizon is also not given. After correction, initial installation (without cleaning) emits 19.0 for tile and 12.3 for vinyl, and vinyl overtakes tile at its first replacement. This matters if the target is near-term.

## C. Missing information

### 15. No cleaning inventory
**Moderate. Certain.**
**Where:** §1.3, Table 1, Table 2.
**Quote:** "Cleaning | 3.2 | 5.0".

Table 1 gives no water, detergent, electricity, frequency or factors, and nothing explains why vinyl is 56% higher. Cleaning is 14% of the corrected tile total.

### 16. Some flows appear to be left out
**Minor. High confidence that they are not listed; they could be inside a factor.**
**Where:** Table 1, §1.3, §5.4.
**Quote:** "no flows above the cut-off were found to be missing".

Not listed: transport of adhesives, grout and levelling compound; waste transport; packaging disposal; and disposal of vinyl adhesive and levelling compound (the tile's 27 kg includes mortar, but vinyl's 4.4 kg covers only plank). No cut-off flows or estimates are reported. The 1% cut-off refers only to climate change, although four categories are reported.

### 17. Factors and data cannot be traced
**Moderate. Certain.**
**Where:** §1.5, Table 1, §2.
**Quote:** "Background data are from ecoinvent 3.10."

Missing: dataset names and geographies; the ecoinvent system model; sources for the gas (0.245) and electricity (0.45) factors; net or gross calorific value for gas; vinyl composition (needed to check the 1.28 incineration factor); and a reference for the producer's declaration.

### 18. Table 3 cannot be verified and may contain error 2
**Moderate, or Major if the error is there. Certain that it cannot be verified; unknown whether it is wrong.**
**Where:** Table 3.
**Quote:** "Fossil resource use | MJ | 340 | 760".

There are no factors or stage results for these categories. Check that all vinyl stages were multiplied by the number of installations.

### 19. Data quality assessment is unsupported
**Minor. High confidence.**
**Where:** §1.5.
**Quote:** "good for technology and time, and fair for geography in the case of the vinyl".

No criteria or scoring are given, tile geography is not rated, and precision and completeness are not assessed.

### 20. Items a journal will expect
**Minor. High confidence that they are absent.**
**Where:** whole manuscript; for example §1.1, "following the ILCD Handbook", which has no citation.

There is no reference list, comparison with published results or declarations, statement on ISO 14040/14044 conformity, explicit statement of who commissioned the work, or funding, competing-interest and data-availability statements.

## Text to revise once errors 1 and 2 are fixed

| Where | Draft says | Corrected position |
|---|---|---|
| Abstract | 44.7 vs 39.6; "vinyl is 11% lower" | 22.6 vs 49.8; tile is 55% lower |
| Abstract, §5.1 | Gas "dominates"; 30.6, 69% | 8.5, 38%; still the largest tile item but not "by far", with cleaning at 3.2 and transport at 2.9 |
| §5.1 | Vinyl manufacture 65%, incineration 14% | 52% and 28% |
| §5.1 | Cleaning is a larger share for vinyl | Reversed: 14% tile, 10% vinyl |
| §6 | Vinyl lower; recommended "on carbon grounds" | Tile lower in the corrected base case, subject to point 8 (service lives) |
| §6 | "Gas use at the tile plant is the main reason" | No longer applies; vinyl's repeated production and disposal drive the difference |
| §6 | Vinyl's advantage "applies to climate change only" | Vinyl is higher in all four reported categories, subject to point 18 |

## What this check covers

I recalculated Table 2 and §5.2 from Table 1 and the text. All stage values except cleaning can be reproduced, including the two errors. I could not check cleaning, Table 3 or the emission factors against their sources. The points about ILCD, ISO 14044 and EN 15978 come from my knowledge of those documents, not from checking their text, so verify them before citing them.
