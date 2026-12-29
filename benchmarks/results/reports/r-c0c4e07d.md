# Pre-submission check: Retwine vs Classic T-shirt LCA

I checked the draft for internal consistency, recalculated the climate results from Tables 1 and 2, and compared the method with ISO 14040/14044. I used only the draft and my own background knowledge. I looked nothing up, so check ISO clause numbers against your copies. As requested, there is no accept or reject recommendation.

**Severity:** *Critical* overturns or invalidates the comparative claim. *Major* changes reported results, blocks verification, or leaves a key test or requirement unmet. *Moderate* weakens robustness or transparency. *Minor* is small or presentational.
**Confidence:** *Certain* (follows directly from the text or arithmetic), *High*, *Medium*, *Low*.

## Overview

| # | Problem | Severity | Confidence |
|---|---|---|---|
| 1 | Retwine wears out before delivering the functional unit | Critical | High |
| 2 | "Lower in every category" contradicts Table 4 | Critical | Certain |
| 3 | No panel critical review | Critical | High |
| 4 | Washing calculated with the wrong country's grid factor | Major | Certain |
| 5 | Water saving given as both 48% and 40% | Major | Certain |
| 6 | Toxicity and land use left out | Major | High |
| 7 | Too little reported to verify the results | Major | Certain |
| 8 | Virgin lint data barely documented | Major | High |
| 9 | Sensitivity and uncertainty analysis incomplete | Major | High |
| 10 | Ginning allocation not justified or tested | Major | High / Medium |
| 11 | Effect of cutting-waste allocation underplayed and not reproducible | Moderate | High |
| 12 | Origin of Retwine production data unclear | Moderate | Medium |
| 13 | Use-phase assumptions weakly supported | Moderate | High |
| 14 | Cut-off and completeness | Moderate | Medium |
| 15 | Data quality assessment and sources incomplete | Moderate | High |
| 16 | No references or declarations | Moderate | Certain |
| 17–21 | Smaller points | Minor | Low to High |

## Critical

### 1. Retwine does not deliver the functional unit
**Critical. Confidence: High.** §1.2, §5.3

> §1.2: The reference flow for each alternative is one shirt, its paper band and 50 washes.

> §5.3: Retwine shirts reached the level of pilling and seam distortion at which testers retire a shirt after 35 washes on average, compared with 55 washes for Classic shirts.

The functional unit is 50 wear-and-wash cycles, but on your own trial one Retwine shirt provides 35. The two systems are therefore not equivalent (ISO 14044, 4.2.3.7). Retwine needs 50/35 = 1.43 shirts. Using your stage values, with washing corrected as in no. 4 (kg CO2e per 50 washes):

| Case | Classic | Retwine | Retwine vs Classic |
|---|---|---|---|
| Draft assumption: one shirt each | 2.90 | 2.72 | −6% |
| Classic 1 shirt, Retwine 1.43 | 2.90 | 3.60 | **+24%** |
| Classic 0.91 (50/55), Retwine 1.43 | 2.69 | 3.60 | **+34%** |

- The reversal also occurs with the draft's washing values (+22% and +30%).
- To break even on climate, Retwine would need about 46 washes if Classic counts as one shirt, or 51 if Classic is credited with 55. The trial gives 35.
- Other categories can only be roughly estimated, because no stage split is given. Scaling the totals suggests that fossil resource use, eutrophication and acidification would all be higher for Retwine (the last two unless washing makes up most of their totals). The water saving would shrink from 40% to roughly 6–15%, assuming washing is a small share of water use.

The trial sits under "further observations" and is absent from the abstract, limitations and conclusions. Make lifetime part of the base case and report the trial method (number of shirts, protocol, spread). Testers' retirement point may differ from when consumers discard, so the size of the effect is less certain than the problem itself. If compact spinning is adopted, both the inventory and the trial need redoing.

### 2. The proposed claim is contradicted by your own results
**Critical. Confidence: Certain.** §6, Table 4, §5.1

> §6: Tessellane can state that the Retwine T-shirt has a lower environmental impact than the Classic T-shirt in every category assessed. We recommend that the hangtag carry this statement with a link to the study report.

> §5.1: Fossil resource use is slightly higher for Retwine

Table 4 shows 40.6 MJ against 39.8 MJ (+2%), so the claim is false even before no. 1. "Lower environmental impact" also stretches five categories to the environment as a whole. ISO 14021 (5.3) rejects vague or non-specific claims, and the consumer-protection rules in Oskarel should be checked. Remove the claim and the recommendation. Any later wording should name the category, the size of the difference and the conditions.

### 3. No critical review by a panel
**Critical for the intended use. Confidence: High.** §1.1, §1.6

> §1.1: It therefore contains a comparative assertion intended to be disclosed to the public

> §1.6: The study was reviewed internally by Tessellane's sustainability team, which checked the calculations and data sources.

For public comparative assertions, ISO 14044 (6.1, 6.3) requires review by a panel of interested parties, with an external independent chair and at least three members. The report must also describe that review (5.3). Internal review does not meet this, and journal peer review does not replace it. Conformity with ISO 14044 cannot currently be claimed for the hangtag use.

## Major

### 4. Washing uses the Veltria grid factor, not Oskarel's
**Major. Confidence: Certain.** Table 3, Abstract, §5.1, §6

> Table 3: Use (50 washes) | 1.00 | 1.00

> Abstract: Both shirts are manufactured in Veltria and used in Oskarel.

1.10 kWh × **0.68** + 0.12 kg × 1.5 + 0.10 m³ × 0.70 = 1.00. With the Oskarel factor (0.38) the result is **0.67**.

| kg CO2e | Draft | Corrected |
|---|---|---|
| Classic total | 3.23 | 2.90 |
| Retwine total | 3.05 | 2.72 |
| Difference | 0.18 (5.5%) | 0.18 (6.1%) |
| Largest Classic stage | washing, 31% | wet processing, 29% (then fibre 25%, washing 23%) |

After correction, washing is not the largest stage for either shirt, so this is wrong:

> §5.1: Washing is the largest climate change stage (31% of the Classic total)

The following then holds for Retwine but not for Classic, where fibre supply exceeds washing:

> Abstract: Washing and wet processing are the largest contributors to climate change.

Check whether the other four categories use the same wrong electricity supply.

### 5. Two different water results
**Major. Confidence: Certain.** Abstract against Table 4 and §6

> Abstract: Retwine also reduces water use by 48%

> §6: water use by 40%

Table 4 gives (13.2 − 7.9) / 13.2 = 40%. A 48% saving is also impossible on this inventory: virgin lint falls by only 47% (0.248 to 0.131 kg), and apart from lint and its transport Retwine uses as much of every input as Classic, or more.

### 6. Impact categories too narrow for a comparative claim
**Major. Confidence: High.** §3

> §3: These categories cover the main known concerns of cotton cultivation and energy-intensive textile processing.

Pesticide toxicity is one of the best-known concerns with cotton, and dye-house chemicals add another. Yet there is no freshwater ecotoxicity, human toxicity or land use. ISO 14044 (4.4.5) requires a sufficiently comprehensive set of indicators for public comparisons. Report the full EF 3.1 set or justify each omission.

### 7. The results cannot be verified from what is reported
**Major. Confidence: Certain.** §2, §4, §5.1

> §5.1: Water use is dominated by cotton irrigation, which is why it falls much more than climate change does.

Missing:
- irrigation water, fertiliser, pesticides and field emissions;
- dye-house water, effluent and discharges;
- factors for the four non-climate categories, and stage results for them;
- loss rates between yarn (0.223 kg) and finished shirt (0.180 kg);
- distribution distances and background dataset names.

Recycling and inbound transport flows appear only in prose, not in Table 1. The irrigation explanation has no supporting breakdown.

### 8. Virgin lint data are barely documented
**Major. Confidence: High.** §1.5, Table 2

> §1.5: Virgin lint data are 2025 values from a ginning cooperative and cover cultivation and ginning.

The lint saving drives Retwine's advantage: 0.34 kg CO2e gross, against a net difference of 0.18. State:
- country and river basin (AWARE water factors range from 0.1 to 100);
- irrigation volume and yield;
- whether 2.90 kg CO2e/kg includes field N2O and land-use change;
- whether 2.90 is already after the 85% allocation;
- why one year and one cooperative are representative, since yields vary and multi-year averages are usual.

### 9. Sensitivity and uncertainty analysis misses important choices
**Major. Confidence: High.** §3, §5.2

> §3: Sensitivity analyses address the lint factor, the allocation of cutting waste and tumble drying.

> §5.2: Retwine had the lower climate change result in 94% of Monte Carlo runs and the lower water use result in all runs.

- Lifetime, ginning allocation, recycler energy, spinning loss and grid factors are not tested.
- For scale, the climate difference disappears if the lint factor is about 1.39 instead of 2.90 (−52%, well outside ±30%), or if recycler energy emissions are 2.3 times as high.
- Monte Carlo results cover two of five categories, yet the claim covers all five.
- Nothing shows whether differences such as 2% or 8% are significant (ISO 14044, 4.5.3 and 5.3).

### 10. Ginning allocation is not justified or tested
**Major. Confidence: High that the test is missing; Medium on its effect.** §1.4

> §1.4: burdens are divided between cotton lint and cottonseed by economic value (85% to lint)

There is no justification against the ISO order of preference (physical relationships before economic value), no price basis and no sensitivity test, which ISO 14044 (4.3.4) requires when alternatives apply.

It could decide the result. I assume that 2.90 is after the 85% split and that lint is about 40% of lint-plus-seed mass (my background figure, not from your draft). Mass allocation then gives about 1.37 kg CO2e/kg, and the climate difference falls to about zero. Economic allocation may still be the better base case, but readers need to see this.

## Moderate

### 11. Cutting-waste allocation matters more than the text shows
**Moderate. Confidence: High.** §1.4, §5.2

> §1.4: This was chosen because the waste has a low value compared with fabric and because the approach avoids counting one burden twice

> §5.2: the difference narrows to about 0.11 kg CO2e

The alternative removes about 40% of the climate advantage. It is not in the abstract or conclusions, is not reported for the other categories, and cannot be reproduced because the upstream burden and price source are missing. My rough estimate is that 0.11 needs waste carrying the burden of dyed fabric; undyed fabric would give about 0.14. Also say whether the shirts' own scraps were allocated in the same way in this scenario.

### 12. Where do Retwine's production data come from?
**Moderate. Confidence: Medium.** Abstract, §1.5, Table 1

> Abstract: Tessellane Apparel plans to launch Retwine

> §1.5: Foreground data are primary data for 2025 from the spinner, knitter, dye house and sewing plant

The draft does not say whether Retwine was produced in 2025 trials (and at what scale) or whether values were carried over from Classic. Identical knitting, wet-processing and making-up figures suggest some were assumed. Recycled blends may differ in breakage, waste and dye uptake. Mark each value as measured or assumed.

### 13. Use-phase assumptions are weakly supported
**Moderate. Confidence: High.** §1.3, §2, §5.2

> §1.3: 97% of respondents in a 2025 company survey in Oskarel never tumble dry or iron T-shirts; tumble drying is examined separately.

> §5.2: Tumble drying would add the same amount to both results and leave the difference unchanged.

The survey has no sample size, sampling method or questions. The 50-wash lifetime and the load data (0.55 kWh, 50 L, 60 g) have no source. No tumble-drying figure is given. Adding it would leave the absolute difference unchanged but shrink the percentage difference.

### 14. Cut-off and completeness
**Moderate. Confidence: Medium.** §1.3, §1.4, §5.3

> §1.3: Inputs below 1% of mass and energy, such as sewing thread and labels, are cut off, with a total of no more than 5%.

> §5.3: A completeness check found no missing flows above the cut-off

> §1.4: Production scraps from both shirts leave the system without burdens or credits.

There is no environmental-significance criterion, which ISO 14044 (4.2.3.3) expects in public comparisons, and the 5% total is not demonstrated. I find no transport packaging, paper-band disposal or household waste collection. If any scraps or recycler losses go to disposal rather than reuse, their treatment should be counted. These effects are probably small.

### 15. Data quality assessment and sources are incomplete
**Moderate. Confidence: High.** §1.5, Table 2, §5.3

> §1.5: manufacturing data were rated good for time, geography and technology, and lint and washing data moderate.

> §5.3: a consistency check confirmed that data sources, allocation rules and time periods are the same for both shirts.

Reliability and completeness ratings are missing. The recycler data, central to the comparison, are not clearly covered by either rating and have no stated year or measurement method, so "same time periods" cannot be checked. Table 2 factors are not traced to named datasets or sources, and the grid factors have no year.

### 16. Items a journal will expect are absent
**Moderate. Confidence: Certain.** Whole draft

> §1.1: carried out by its product development team in 2026.

There is no reference list, no comparison with published studies, and no competing-interests, funding or data-availability statement. §1.1 says who did the work, but a formal declaration is needed because the commissioner's own product team carried it out.

## Minor

### 17. Waste collection may be counted twice
**Minor. Confidence: Medium.** §2

> §2: as reported by the recycler for its "collection and recycling service". Truck transport of the cutting waste from the garment makers to the recycler (350 km) was added.

If the recycler's diesel already covers collection, this leg is duplicated. The effect is only 0.005 kg CO2e per shirt, to Retwine's disadvantage.

### 18. "50% recycled" describes the spinning input
**Minor. Confidence: Low.** Abstract, §6

> Abstract: Retwine is made of 50% virgin cotton and 50% fibre recycled from pre-consumer cutting waste.

> §6: Replacing half of the virgin cotton in the T-shirt with recycled cutting waste

If the extra spinning loss is mostly short recycled fibre, the yarn holds less than 50% (about 47% if all of it is). Virgin lint input also falls by 47%, not 50%. Check this before wording a label.

### 19. Savings potential was not assessed
**Minor. Confidence: High.** §6

> §6: Wet processing and washing, which do not depend on the fibre, offer the largest further climate savings.

A large stage is not necessarily a large achievable saving, and no options were tested. Also, if shirts must be replaced at different rates (no. 1), wet processing per functional unit does depend on the fibre.

### 20. Capital goods
**Minor. Confidence: Low.** §1.3, §1.5

> §1.3: capital goods are excluded.

ecoinvent background processes normally include infrastructure. Say whether you removed it or whether the exclusion applies only to foreground data.

### 21. Standard editions
**Minor. Confidence: High.** §1.1

> §1.1: following ISO 14040:2006 and ISO 14044:2006.

Cite the amendments too: 14040 Amd 1:2020, and 14044 Amd 1:2017 and Amd 2:2020.

## Recalculated and found consistent
- Lint and recycled fibre masses match the yarn mass and spinning losses.
- All climate stage values except use reproduce from Tables 1 and 2, including inbound transport. The use value reproduces only with the wrong grid factor (no. 4).
- The draft's totals follow from these values. Rows add to 3.24 and 3.06 against totals of 3.23 and 3.05, which is rounding and worth a footnote.
- Table 4 percentages, the 0.07–0.28 lint sensitivity range, and the 4% wash-load shares are correct.

## Not checked
- The Monte Carlo results.
- Background data and the Table 2 factors against their sources.
- The four non-climate results, for which there are no underlying data.
