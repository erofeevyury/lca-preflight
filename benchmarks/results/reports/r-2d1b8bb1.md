# Pre-submission check: LCA of the Retwine and Classic T-shirts

## Most important points

1. Your wear trial says Retwine lasts 35 washes and Classic 55, but the comparison gives each one shirt for 50 washes. Correcting this **reverses the climate result**.
2. Washing electricity was calculated with the Veltria grid factor instead of the Oskarel one. Both totals and the contribution ranking are wrong.
3. The proposed claim of a lower impact "in every category assessed" contradicts your own Table 4.
4. A public comparative assertion needs a panel critical review, and there has been none.

**Severity.** *Critical*: changes or invalidates a headline result or the public claim. *Major*: affects robustness, ISO conformity or reproducibility, and a journal reviewer would probably raise it. *Minor*: limited effect on conclusions.

**Confidence** (High, Medium, Low) is how sure I am that the problem is real.

## Recalculated climate results

These use only the draft's own inputs (kg CO2e per functional unit).

| Case | Classic | Retwine | Retwine vs Classic |
|---|---|---|---|
| Draft as written | 3.23 | 3.05 | -5.5% |
| Oskarel grid for washing | 2.90 | 2.72 | -6.1% |
| Trial lifetimes, draft's grid factor | 3.02 | 3.93 | +30% |
| Both corrections | 2.69 | 3.60 | **+34%** |

## Critical

### 1. The two shirts do not deliver the same function
**Where:** §5.3 against §1.2, abstract, §5.1, §6

**Quote:** "Retwine shirts reached the level of pilling and seam distortion at which testers retire a shirt after 35 washes on average, compared with 55 washes for Classic shirts."

Also: "providing clothing over 50 wear-and-wash cycles" and "The reference flow for each alternative is one shirt".

**Problem:** On your trial, 50 washes need 50/35 = 1.43 Retwine shirts and 50/55 = 0.91 Classic shirts. Retwine then comes out 34% higher (table above). If Classic is instead held at one whole shirt, Retwine is still 24% higher. Retwine would need about 51 washes to break even against Classic's 55.

Other categories (estimated from the Table 4 totals, because washing's share is not reported):
- Fossil resource use is higher for Retwine whatever that share is.
- Eutrophication becomes higher for Retwine unless washing is more than about 79% of the Classic total; for acidification the threshold is about 60%.
- Water use stays lower, but by only about 6% if washing contributes little (more if it contributes more).

Retail and shopping trips are also no longer "identical for the two shirts" per functional unit. A compact spinning process still under test cannot be credited to the product assessed.

**Fix:** Base the reference flows on durability and rework all results and conclusions. Report the trial method, sample size, spread and wash conditions. Test how far real discard behaviour follows the testers' retirement point.

**Severity:** Critical. **Confidence:** High that the comparison is invalid as it stands; Medium on the exact size, which depends on the trial.

### 2. Wrong electricity factor in the use stage
**Where:** Table 3; §5.1; abstract; §6

**Quote:** "Use (50 washes) | 1.00 | 1.00"; "Electricity, Oskarel grid | 0.38"

**Problem:** 1.10 kWh × 0.38 + 0.10 m3 × 0.70 + 0.12 kg × 1.5 = **0.67**, not 1.00. The value 1.00 results from using 0.68, the Veltria factor, although the shirts are washed in Oskarel. Consequences:
- The totals become 2.90 and 2.72. The absolute difference stays 0.18, and the relative difference becomes 6.1%.
- Washing is **not** the largest stage. For Classic the order is wet processing 29%, fibre supply 25%, washing 23%.
- "Washing and wet processing are the largest contributors to climate change" (abstract), "Washing is the largest climate change stage (31% of the Classic total)" (§5.1) and the advice in §6 on where further savings lie need rewriting.

**Fix:** Correct the factor, and check whether the same Veltria dataset was used for washing in Table 4 and in the Monte Carlo model.

**Severity:** Critical. **Confidence:** High.

### 3. The recommended claim is contradicted by the results
**Where:** §6 against Table 4

**Quote:** "Tessellane can state that the Retwine T-shirt has a lower environmental impact than the Classic T-shirt in every category assessed. We recommend that the hangtag carry this statement"

**Problem:** Table 4 shows "Fossil resource use | MJ | 39.8 | 40.6 | +2%", and §5.1 says it "is slightly higher for Retwine". The claim is false even before issue 1 is corrected. The abstract does not mention this trade-off either.

**Fix:** Delete the claim and the recommendation.

**Severity:** Critical. **Confidence:** High.

### 4. No panel critical review
**Where:** §1.6; §1.1

**Quote:** "The study was reviewed internally by Tessellane's sustainability team" and "It therefore contains a comparative assertion intended to be disclosed to the public"

**Problem:** ISO 14044 requires review by a panel of interested parties for such assertions (§4.2.3.8, §6.3): an independent external chair and at least two other members. An internal team does not meet this, so the statement that the study follows ISO 14044 is not currently supported.

**Fix:** Commission the panel after correcting the study, and include its report and your responses.

**Severity:** Critical. **Confidence:** High.

## Major

### 5. Water reduction misreported
**Where:** Abstract

**Quote:** "Retwine also reduces water use by 48%"

**Problem:** Table 4 and §6 give 40%, and (13.2 - 7.9)/13.2 = 40.2%. (The lint saving is about 47%, which may be the source of the slip.)

**Severity:** Major. **Confidence:** High.

### 6. An overall environmental claim goes beyond what the LCA can support
**Where:** §6

**Quote:** "has a lower environmental impact than the Classic T-shirt"

**Problem:** Even with "in every category assessed", a hangtag reader will take this as overall superiority. ISO 14044 §4.4.5 says an LCIA cannot be the sole basis for such an assertion, and ISO 14021 rejects vague or non-specific environmental claims.

**Fix:** Limit any claim to a named indicator, functional unit and conditions, after issues 1 and 2 are resolved. Check the green-claims law that applies in Oskarel.

**Severity:** Major. **Confidence:** High.

### 7. Impact categories are too narrow for a public comparison
**Where:** Abstract; §3

**Quote:** "These categories cover the main known concerns of cotton cultivation and energy-intensive textile processing."

**Problem:** Land use, freshwater ecotoxicity and human toxicity (pesticides), particulate matter, and marine and terrestrial eutrophication (fertiliser) are absent, among others. ISO 14044 §4.4.5 requires a sufficiently comprehensive set for comparative assertions.

**Fix:** Report all EF 3.1 categories, or justify each omission with screening results.

**Severity:** Major. **Confidence:** High.

### 8. Uncertainty and sensitivity analysis do not test what matters
**Where:** §3; §5.2

**Quote:** "Retwine had the lower climate change result in 94% of Monte Carlo runs"

**Problem:**
- The 94% covers parameter uncertainty only, not lifetime or allocation choices.
- The sensitivities are run one at a time. Lint at -30% together with economic allocation of cutting waste leaves roughly 0.01 kg CO2e, essentially no difference (my estimate, inferred from your 0.18 to 0.11 result).
- No uncertainty is reported for eutrophication, acidification or fossil use, although differences in the first two are claimed.
- Lifetime, spinning losses, recycler energy and ginning allocation are not varied.
- The ±30% range and the uncertainty distributions are not justified or reported.

**Severity:** Major. **Confidence:** High.

### 9. Ginning allocation is neither justified nor tested
**Where:** §1.4

**Quote:** "by economic value (85% to lint)"

**Problem:** Economic allocation is common here, but ISO 14044 §4.3.4.2 expects the choice to be justified and alternatives tested. At equal lifetimes, the climate advantage disappears if the lint factor falls below about 1.39 kg CO2e/kg (52% below 2.90). Mass allocation could plausibly lower it that far, because lint is less than half of the lint-plus-seed mass.

**Fix:** Add a mass-allocation sensitivity and give the price data.

**Severity:** Major. **Confidence:** High that the test is missing; Medium on its effect.

### 10. Dye-house water is missing from the inventory
**Where:** Table 1; §1.5

**Quote:** "Tap water and wastewater treatment | m3 | 0.10 | 0.10"; "Dye house data include on-site wastewater treatment."

**Problem:** The 0.10 m3 is exactly the washing water (2 L × 50). Table 1 shows no process water, effluent or sludge for dyeing, which is normally water-intensive and well above a 1% cut-off. This could change the water use and eutrophication totals and percentages.

**Fix:** Add the flows, or show where they are accounted for.

**Severity:** Major. **Confidence:** High that they are not listed; Medium that they are left out of the calculation.

### 11. The results cannot be reproduced
**Where:** §1.5; Tables 1, 2 and 4

**Quote:** "Background processes come from ecoinvent 3.10 (cut-off system model)."

**Problem:**
- No dataset names or factor sources are given.
- Factors are shown for climate change only.
- There is no cotton growing region, irrigation volume, fertiliser or field-emission data, or statement on land-use change. AWARE results depend strongly on location.
- There is no stage breakdown for the other four categories, so "Water use is dominated by cotton irrigation" cannot be checked.

**Severity:** Major. **Confidence:** High.

### 12. Origin and quality of the Retwine-specific data are unclear
**Where:** Abstract; §1.5; §2

**Quote:** "plans to launch Retwine"; "primary data for 2025 from the spinner, knitter, dye house and sewing plant"

**Problem:** For a product not yet launched, say whether the 15% spinning loss, 0.758 kWh and downstream values come from full production, pilot runs or estimates, and in what volume. Identical knitting, dyeing and making-up inputs need support. The recycler is not listed among the primary data providers, and its data have no year, verification or pedigree rating, although they drive the recycled-fibre burden.

**Severity:** Major. **Confidence:** High that this is not stated.

### 13. Not yet in the form of a journal article
**Where:** Whole manuscript

**Quote:** "carried out by its product development team"; "We recommend that the hangtag carry this statement"

**Problem:**
- There are no references at all, and no comparison with published cotton or recycled-cotton LCAs.
- I see no competing-interest, funding or data-availability statements. The company assessing its own product must be declared.
- Marketing advice does not belong in the conclusions, and the scientific audience and research contribution are not stated.
- There is no system-boundary diagram.
- The reporting items in ISO 14044 §5.2 and §5.3 are incomplete, including the note that LCIA results are relative and do not predict actual impacts.
- The ISO amendments (14040 Amd 1:2020; 14044 Amd 1:2017 and Amd 2:2020) are not cited.

**Severity:** Major. **Confidence:** High.

## Minor

### 14. Cutting-waste allocation is incompletely specified
**Where:** §1.4; §5.2

**Quote:** "Production scraps from both shirts leave the system without burdens or credits."; "waste priced at 5% of the fabric price per kilogram"

**Problem:** In the economic-allocation scenario, your own scraps should also carry a share, for consistency with the incoming waste. The price source and the fabric burden allocated (greige or dyed) are not given, so 0.11 cannot be reproduced. The effect on the difference is probably small.

**Severity:** Minor. **Confidence:** Medium.

### 15. Possible double counting of collection transport
**Where:** §2

**Quote:** "its \"collection and recycling service\". Truck transport of the cutting waste from the garment makers to the recycler (350 km) was added."

**Problem:** The recycler's diesel may already cover this trip. If so, Retwine is overstated by about 0.005 kg CO2e.

**Fix:** Confirm the service boundary with the recycler.

**Severity:** Minor. **Confidence:** Medium that this needs checking; Low that it is actually double counted.

### 16. The 50% recycled content may be an input share
**Where:** Abstract; §1.2

**Quote:** "Retwine is made of 50% virgin cotton and 50% fibre recycled"

**Problem:** Equal inputs do not guarantee equal shares in the yarn if short recycled fibres are lost preferentially. If virgin fibre still lost only 10% within the blend, the yarn would be about 47% recycled.

**Fix:** Verify the content of the finished product before labelling it.

**Severity:** Minor for the LCA; more important if the figure goes on the label. **Confidence:** Low to Medium.

### 17. Cut-off rule is incomplete
**Where:** §1.3

**Quote:** "Inputs below 1% of mass and energy ... are cut off, with a total of no more than 5%."

**Problem:** There is no environmental-significance criterion, which ISO 14044 §4.2.3.3 expects for comparative assertions, and the 5% total is not demonstrated. Also state whether capital goods were removed from the ecoinvent background data.

**Severity:** Minor. **Confidence:** High.

### 18. Completeness and consistency checks are overstated
**Where:** §5.3

**Quote:** "data sources, allocation rules and time periods are the same for both shirts"

**Problem:** Retwine has an extra supplier and an extra allocation rule, and the recycler's data period is not given. The "no missing flows" finding also needs revisiting (issue 10).

**Severity:** Minor. **Confidence:** Medium.

### 19. Use and end-of-life assumptions are thinly documented
**Where:** §1.3; §1.4; §2; §5.2

**Quote:** "97% of respondents in a 2025 company survey"; "tumble drying is examined separately"

**Problem:** Survey size, sampling and questions are missing, as are wash temperature and sources for the machine's energy, water and detergent use. The 50-wash lifetime has no source. Tumble-drying results are never shown. The assumption of 100% incineration has no source.

**Severity:** Minor. **Confidence:** High.

### 20. Inventory gaps
**Where:** Table 1; §2

**Quote:** "Yarn | kg | 0.223"; "Paper band | kg | 0.010"

**Problem:**
- The 19% loss from 0.223 kg yarn to a 0.180 kg shirt is not broken down by process, and scrap treatment is not described.
- Distribution distances are not stated (the tonne-kilometres imply 9,000 km by ship and 800 km by truck).
- No transport packaging is listed.
- Disposal of the paper band is not shown.

**Severity:** Minor. **Confidence:** High.

### 21. Table 3 columns do not add up as printed
**Where:** Table 3

**Quote:** "Total | 3.23 | 3.05"

**Problem:** The rounded entries sum to 3.24 and 3.06. This is rounding, not an error; add a note.

**Severity:** Minor. **Confidence:** High.

## Checked and found consistent

- The yarn balance from lint and recycled fibre inputs.
- The washing quantities (1.10 kWh, 0.10 m3, 0.12 kg).
- The climate values for every stage except use.
- The percentages in Table 4.
- The §5.1 percentages (against Table 3 as printed).
- The ±30% lint range of 0.07 to 0.28.

## Limits of this check

I had only the draft, with no source data, calculation files or trial report, and I did not use the web. I could not check the emission factors against their sources, the non-climate results or the Monte Carlo runs. The ISO clause numbers and requirements come from my background knowledge, so verify them against the standards before citing them.
