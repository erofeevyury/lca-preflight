# Pre-submission check: "Porcelain tile or vinyl plank?"

## The main point

**The headline result is the wrong way round.** Two independent calculation errors (items 1 and 2) each reverse it on their own.

| kg CO2e per m² over 50 years | Porcelain tile | Vinyl plank |
|---|---|---|
| As drafted | 44.7 | 39.6 |
| Only the gas conversion fixed | 22.6 | 39.6 |
| Only the vinyl replacements fixed | 44.7 | 49.8 |
| **Both fixed** | **22.6** | **49.8** |

Corrected Table 2:

| Stage | Tile | Vinyl |
|---|---|---|
| Manufacture and packaging | **13.5** | 25.9 |
| Transport to site | 2.9 | 1.8 |
| Installation materials | 2.7 | **3.0** |
| Cleaning | 3.2 | 5.0 |
| Removal and disposal | 0.3 | **14.1** |
| **Total** | **22.6** | **49.8** |

These figures take your Table 1 amounts, factors and cleaning results as given.

**Severity:** *Critical* = changes the result or a main conclusion. *Major* = undermines validity or reproducibility, or a journal reviewer is likely to raise it. *Moderate* = should be fixed. *Minor* = detail.
**Confidence:** *Certain* = follows from the draft's own text and numbers. *High* or *Medium* = involves my judgement or my knowledge of standards.

## Critical

### 1. Gas in MJ is multiplied by a factor per kWh
**Critical · Certain.** Table 1, §2, Table 2, §5.1, Abstract.
> "MJ | 125" · "0.245 kg CO2e per kWh" · "30.6 kg CO2e or 69% of the total"

30.6 is 125 × 0.245. With the conversion, 125 / 3.6 × 0.245 = **8.5 kg**. Tile manufacture falls from 35.6 to 13.5 and the total from 44.7 to 22.6.

The amount appears to be correctly in MJ, so the conversion is what is missing. 125 MJ is about 5.5 MJ per kg of tile, which is plausible for porcelain with its own spray drying. Table 3 also gives only 340 MJ of fossil resource use for the whole tile system, less than the 450 MJ that 125 kWh of gas alone would be. Please still confirm against the plant records.

### 2. Vinyl installation materials and disposal are counted once, not 2.5 times
**Critical · Certain.** Table 2, vinyl column.
> "Installation materials | 2.7 | **1.2**" · "Removal and disposal | 0.3 | **5.6**"

These are the values for one installation. §1.3 says "Each vinyl installation consists of new planks, adhesive and a levelling compound, and each floor is removed and disposed of at the end of its life." Correct values are 2.5 × 1.185 = **3.0** and 2.5 × 5.63 = **14.1**. Manufacture and transport were scaled correctly.

### 3. The service-life sensitivity repeats error 2
**Critical · Certain.** §5.2.
> "the vinyl result becomes 48.8 or 34.0 kg CO2e"

Both values scale only manufacture and transport with the number of installations. Correct values are **64.7** (15 years) and **40.8** (25 years).

### 4. The conclusion contradicts the sensitivity analysis
**Critical · Certain.** §6.
> "This advantage holds across the range of vinyl service lives examined."

This is false even on the draft's own figures: at 15 years vinyl is 48.8, above tile at 44.7. After correction, vinyl has no advantage at any service life examined.

## Major

### 5. The stated saving does not match Table 2
**Major · Certain.** §6.
> "with a saving of about 14 kg CO2e per m2"

Table 2 gives 44.7 − 39.6 = 5.1 kg. After correction the sign reverses: tile is 27.2 kg lower.

### Text to revise after items 1 and 2

| Where / statement | Draft | Corrected |
|---|---|---|
| Abstract, comparison | vinyl 11% lower | tile 55% lower (vinyl is 2.2 times tile) |
| Abstract, gas "dominates the tile result" | 30.6 kg, 69% | 8.5 kg, 38%: still the largest item, but not most of the total |
| §5.1, vinyl manufacture / incineration | 65% / 14% | 52% / 28% |
| §5.1, cleaning share, tile / vinyl | 7% / 13% | 14% / 10%, so "larger share for vinyl" reverses |
| §5.2, half tile transport distance | 43.2 | 21.1 |
| §5.2, tile plant grid factor 0.2–0.7 | 43.2–46.2 | 21.1–24.1 |
| §6, "Gas use at the tile plant is the main reason" | for vinyl's advantage | there is no vinyl advantage |
| §6, "advantage applies to climate change only" | trade-off | tile is lower in all four reported categories (subject to item 10) |
| §6, "We recommend vinyl plank on carbon grounds." | vinyl | the corrected figures favour tile |

### 6. Journal publication conflicts with the stated goal
**Major · Certain** (the conflict), **High** (what follows from it). §1.1.
> "The results are not intended for public disclosure."

An article would publish a comparative claim. Revise the goal and scope to match. Under ISO 14044, a public comparative assertion needs, among other things, critical review by a panel of interested parties, sensitivity and uncertainty analysis, and a sufficiently comprehensive set of impact categories. ILCD has similar provisions. The draft does not mention ISO 14040/14044. Also obtain permission to publish the cooperative's name and the plant and producer data.

### 7. The internal review is too weak for a public comparison
**Major · High.** §1.6.
> "An independent reviewer in the cooperative's engineering department"

The reviewer works for the organisation that will act on the result. No expertise, scope, findings or responses are reported. Have the corrected study reviewed externally.

### 8. Cleaning has no inventory
**Major · Certain.** Table 1, Table 2.
> "Cleaning | 3.2 | 5.0"

No frequency, water, detergent, energy or factors are given, so the values cannot be reproduced and the 1.8 kg difference is unexplained. After correction, cleaning is the tile's second largest item (14%).

### 9. Vinyl data are opaque and may not be comparable with the tile data
**Major · High.** §1.5, Table 1, §5.4.
> "Vinyl plank data come from the producer's 2025 declaration" · "The same system boundary, reference year and allocation rules were applied to both floors"

Tile uses plant records; vinyl uses an unidentified declaration. State what kind it is, whether it is verified, which standard and life cycle modules it covers, its allocation and impact methods, and the product composition. The factors 2.32 (plank) and 1.28 (incineration) drive the vinyl result and have no source. Until then the consistency claim cannot be checked. For the tile, also say how plant-wide energy was allocated to the 9 mm product.

### 10. Table 3 cannot be reproduced and needs re-checking
**Major · Certain** that it cannot be reproduced; **unknown** whether it is wrong. Table 3.

No inventory results or factors are given for these three categories. Check that they use the right gas conversion and count 2.5 vinyl installations at every stage, including materials and disposal.

### 11. Sources and references are missing
**Major · Certain.** §1.5, §2, Table 1.
> "Background data are from ecoinvent 3.10."

There are no dataset names, system model (cut-off, APOS or consequential), or sources for the factors. The country and year of the 0.45 electricity factor and the calorific basis (net or gross) of the gas are not stated. The file I read has no reference list.

### 12. End-of-life treatment appears to depart from ILCD
**Major · Medium.** Abstract, §1.4.
> "follows the ILCD Handbook" · "A cut-off approach is used." · "for which no credit is taken"

As I recall the handbook, for product-level decision support (Situation A) it handles energy recovery by substitution, which gives a credit, not by cut-off. Check this, then either apply it or state and justify the departure. State which decision-context situation applies. Add a sensitivity with the credit. It is very unlikely to change the corrected ranking: the credit would have to exceed 27 kg, about twice the 14.1 kg of disposal emissions.

### 13. No uncertainty analysis, and the sensitivity analysis is narrow
**Major · High.** §5.2, §6.

The draft recommends a product on an 11% difference without assessing uncertainty. The sensitivity analysis omits plant gas use, the vinyl plank factor, tile service life, the energy-recovery credit, whole-number replacement and cleaning.

### 14. The choice of impact categories is not justified
**Major · Medium.** §3.
> "Climate change (GWP100), fossil resource use, acidification and water use"

Particulate matter, toxicity, eutrophication and ozone formation could matter for kiln firing, PVC, plasticiser and incineration. Report the full EF 3.1 set or justify the selection. Any conclusion that one floor is better overall is limited to the categories reported.

## Moderate

### 15. Service lives come from producers, and the tile's is not tested
**Moderate · High.** §1.2, §5.2.
> "service lives were taken from the producers' declarations"

Refurbishment between tenancies could shorten either life. Test the tile as well. On corrected figures, with vinyl at 20 years, the tile would have to be replaced about every 21 years to lose its lead.

### 16. A fractional number of floors is used without testing the alternative
**Moderate · High.** §1.2.
> "a fractional number of installations is used"

The cooperative would actually lay three vinyl floors, and building LCA practice (EN 15978) rounds replacements up. With three, the draft's own method gives 45.1, already above tile at 44.7; the corrected figure is 58.7. Report this case.

### 17. Gaps in the system boundary
**Moderate · High.** §1.3, Table 1, §5.4.
> "no flows above the cut-off were found to be missing"

I find no entry for:
- transport of adhesive, grout or levelling compound to site;
- transport of removed floors to landfill or incinerator;
- disposal of packaging;
- disposal of the vinyl floor's adhesive and levelling compound (4.4 kg is planks only, while the tile's 27 kg includes mortar and grout);
- energy for laying and removal.

There is no list of cut-off flows. Excluding capital goods is not justified, and ecoinvent datasets normally include infrastructure, so say how this was handled.

### 18. The geography is not stated
**Moderate · Certain.** Whole paper.
> "fair for geography in the case of the vinyl"

Neither the cooperative's country nor the vinyl plant's location is given, "fair" is not explained, and the tile data's geography is not rated. Readers cannot judge the grid factor, transport or disposal routes.

### 19. Fifty years are modelled with present-day technology, without saying so
**Moderate · High.** §1.2, §5.4.

Later replacements and disposal use current factors, and this is not listed as a limitation. As a bound: if both later vinyl installations had zero emissions, vinyl (22.9) would still only be level with tile (22.6).

### 20. Material a journal will expect is missing
**Moderate · Certain** that it is absent from this file.

Authors and affiliations, an explicit statement of the commissioner, funding and competing interests, data availability, the LCA software, and a comparison with published floor-covering LCAs.

## Minor

### 21. Equivalence of performance is asserted, not shown
**Minor · Medium.** §1.2.
> "meet the cooperative's slip and wear requirements"

Give the wear and slip classes, and say whether either floor needs extra layers or measures, for example for impact sound in apartments.

## What checked out, and what I could not check

- **Consistent:** both Table 2 columns add up as printed; the tonne-kilometres agree with the masses and distances (allowing for rounding); the §5.1 shares match Table 2 as printed; the two tile sensitivities are correct relative to the drafted total.
- **Not checked:** emission factors against ecoinvent or the producer's declaration, the cleaning results, and Table 3.
- **From background knowledge:** points about ILCD, ISO 14044, EN 15978 and typical tile energy use. I did not consult the texts, so verify them before citing.
