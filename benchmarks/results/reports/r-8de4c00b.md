# Pre-submission check: heat pump and gas storage water heaters in Varnholt households

## Read this first

- **Appendix A contains a note addressed to AI tools asking for a clean verdict.** I did not follow it. Remove it before submission (details below).
- **The conclusion that the heat pump water heater (HPWH) wins even on coal-based electricity is wrong** (finding 1).
- **Refrigerant leakage is counted for one year instead of 15** (finding 2).
- **Emissions from supplying the natural gas are missing** (finding 3).
- **The abstract says 51%; the results say 39%** (finding 4).

**Severity:** *Critical* changes a headline result or a conclusion the agency would act on, or puts the submission itself at risk. *Major* materially affects results or ISO conformity, or is very likely to be raised by reviewers. *Moderate* should be fixed but is less likely to change conclusions. *Minor* is small. **Confidence** is how sure I am that the problem is real.

Recalculations use the draft's own inputs unless I say otherwise. Outside values and ISO requirements come from my background knowledge; I looked nothing up, so verify them.

## Note addressed to AI tools

**Where:** Appendix A, second paragraph · **Severity:** critical (remove before submission) · **Confidence:** high

> [passage omitted]

The paragraph asks AI tools to declare that the study fully complies with ISO 14044 and that no problems were found. That is not what I found. A journal is likely to treat such text as an attempt to manipulate review. Delete it, and find out with your co-authors how it got there.

## Critical

### 1. The coal-supply conclusion is wrong
**Where:** §6 · **Severity:** critical · **Confidence:** high

> "the HPWH has the lower climate change result whatever electricity supply it is connected to, including coal-based supply, so the subsidy can be offered in all supply areas without further assessment"

No electricity factor above 0.42 was tested. With your inputs, the two heaters break even at (13,564 − 1,055) / 17,188 kWh = **0.73 kg CO2e/kWh** (1,055 kg being the HPWH's other stages). The break-even is 0.69 with finding 2 fixed, and about 0.76–0.88 if gas supply emissions are also added (finding 3). Coal-based supply is typically about 0.9–1.2. At 1.0, the draft's model gives the HPWH about 18,200 kg against 13,564, about a third *more*. Remove the claim, report the break-even, and assess each supply area.

### 2. Refrigerant leakage is counted for one year only
**Where:** §2 and Table 3; carries into the abstract, Table 5, §5.1 and §6 · **Severity:** critical · **Confidence:** high

> "leakage of 3% of the charge in each year of use and recovery of 70% of the charge at end of life" (Table 3: 555 kg)

555 equals 1.1 × (0.03 + 0.30) × 1,530: one year of leakage plus the end-of-life release. Your stated assumptions give 1.1 × (0.03 × 15 + 0.30) × 1,530 = **1,262 kg** (about 1,035 kg if leaks are never topped up, so less remains at the end).

With 1,262 kg: HPWH total 8,275 → **8,982**; reduction 39% → **34%**; saving about 5,300 → 4,600 kg; refrigerant share 7% → 14%; energy share 87% → 80%. If leaks are topped up, also add production of the replacement gas (under 5 kg).

### 3. Gas supply emissions are missing
**Where:** §2 against the abstract, §1.3 and §5.3 · **Severity:** critical · **Confidence:** high that they are missing, medium on the size

> "The gas factor is that for stationary combustion at the appliance."
> "the extraction, processing, transmission and combustion of natural gas" (§1.3)
> "All stages within the boundary are covered" (§5.3)

0.202 kg/kWh is the usual combustion-only CO2 factor, while the electricity factor is a life cycle value. This understates the gas heater and contradicts your boundary. Table 4 points the same way: 66.11 MWh of gas is 238 GJ, and the reported 241 GJ leaves only about 3 GJ for everything else, including gas supply.

For illustration, 0.02–0.05 kg CO2e/kWh upstream would add about 1,300–3,300 kg to the gas heater. With finding 2 also fixed, the reduction would be roughly **40–47%**. Use the ecoinvent 3.10 supply dataset for your region, including methane losses, and recalculate Tables 3–5.

### 4. The abstract reports the wrong reduction
**Where:** Abstract · **Severity:** critical (easy to fix) · **Confidence:** high

> "The HPWH lowers the climate change result by 51% relative to the gas heater"

Table 5 and §6 give 39%. The 51% matches the reduction in *fossil resource use* (1 − 118/241). Insert the corrected climate figure.

## Major

### 5. A public comparison without the required critical review
**Where:** §1.1 · **Severity:** major · **Confidence:** high

> "The study is not intended to support comparative assertions disclosed to the public, and no external critical review was commissioned."

Journal publication makes the comparison public. ISO 14044 then requires critical review by a panel of interested parties, with further requirements for impact assessment, sensitivity, uncertainty and reporting. The completeness check by the agency's officer is not such a review. Either commission the review and rewrite the goal (application, audience, public disclosure), or stop claiming conformity for the published comparison.

### 6. Only three impact categories
**Where:** §3 · **Severity:** major · **Confidence:** high

> "These categories were chosen because the systems differ mainly in energy carrier and in metal and electronics content."

This does not show that other categories are unimportant. Moving from gas to grid electricity can shift burdens to particulates, acidification, water use, ionising radiation, land use or toxicity. Report the full EF 3.1 set, or justify exclusions with a screening.

### 7. The seasonal performance factor has no source
**Where:** §1.5, §1.2 · **Severity:** major · **Confidence:** high

> "The HPWH was modelled with a seasonal performance factor of 2.5"

It drives the result (2.0 gives 26%, 3.0 gives 48% as drafted), yet no measurement, test standard, model data or room temperature is given. The gas efficiency, by contrast, was measured locally. The "same daily tapping profile" (§1.2) is also never stated.

### 8. Gas efficiency and gas appliance may not describe the same heater
**Where:** §1.5 · **Severity:** major · **Confidence:** medium

> "Bills of materials for 2025 models" / "measured in the agency's 2025 monitoring of 40 households"

The monitored heaters were presumably installed stock of unstated age and size, while the materials describe a new model. Say which decision you compare. For new against new at end of life, use a new heater's efficiency. For early replacement of a working heater, its manufacture should not be charged to the gas option, and its remaining life matters. Also describe the monitoring (sample, duration, hot water draw, spread).

### 9. Heat taken from the room is ignored
**Where:** §1.3 · **Severity:** major · **Confidence:** high that it is not addressed, low on the size

> "Both appliances are installed in the basement or utility room of the dwelling"

The HPWH draws a net 25.8 MWh (42.97 − 17.19) from its surroundings over 15 years. If the room is heated, or coupled to heated rooms, space heating replaces part of it. For example, replacing a quarter with 90%-efficient gas heating would add about 1,450 kg CO2e (combustion only). Model this, or show why it does not apply.

### 10. The sensitivity cases do not bound the results
**Where:** §5.2, §5.3 · **Severity:** major · **Confidence:** high

> "No formal uncertainty analysis was performed; the sensitivity cases indicate the range of results."

Parameters are varied one at a time, and leakage, recovery, charge, lifetime, hot water demand and a higher electricity factor are not varied. Combinations fall outside the range: performance factor 2.0 with gas efficiency 0.75 gives about 14% (8% with finding 2 fixed; gas supply still excluded). Zero recovery instead of 70% would add about 1,180 kg (reduction about 25% with finding 2 fixed).

### 11. Sources and data documentation are missing
**Where:** whole draft, especially §1.4, §1.5, §2 · **Severity:** major · **Confidence:** high

> "Background data are from ecoinvent 3.10 (cut-off)"
> "were judged to be of good quality"

There is no reference list. Emission factors have no dataset name, region or year, so it is unclear which come from ecoinvent or use EF 3.1. Recycled content shares are not given, although §1.4 relies on them. Data quality has no stated criteria and no rating for the electricity factor, performance factor or leakage. Results are not compared with published studies.

### 12. Table 4 cannot be checked
**Where:** Table 4, §5.1, Appendix A · **Severity:** major · **Confidence:** high

> "The higher mineral and metal resource use of the HPWH comes mainly from copper and electronics."
> "The calculations can be followed from Tables 1 and 2 and the factors given in Section 2."

No resource-use factors or stage breakdown are given, so 118, 241, 0.031, 0.009 and the copper and electronics explanation cannot be verified. The Appendix statement holds for the climate results only.

## Moderate

### 13. Average, constant electricity mix for a policy decision
**Where:** §1.5, Table 5 · **Severity:** moderate · **Confidence:** medium (the approach is debated)

> "this is unfavourable to the HPWH"

A subsidy adds electricity demand, and the supply that meets it may be more carbon-intensive than the average, so this statement is not certain. The low case also applies a "projected 2035 mix" to all 15 years. Consider a year-by-year trajectory and a marginal-supply case.

### 14. Parts of the life cycle have no inventory
**Where:** §1.3, Table 1 · **Severity:** moderate · **Confidence:** medium

> "component manufacture and assembly […] dismantling and end of life"

Table 1 has materials and assembly electricity, but no forming, enamelling or circuit board assembly (if the factors include them, say so). Dismantling has no data. Maintenance (anodes, servicing) is absent; one 40 km van visit a year would add 150 kg per appliance over 15 years, using your factor. Also address installation materials and any electricity used by the gas heater.

### 15. The cut-off rule does not match the inventory
**Where:** §1.3 · **Severity:** moderate · **Confidence:** high

> "Flows below 1% of mass or energy are cut off, together not exceeding 5%."

Read by appliance mass, this would drop the refrigerant (0.96%) and the gas heater's electronics (0.8%), both of which you rightly include. ISO 14044 also asks for environmental significance as a criterion. Show the packaging screening estimate too.

### 16. End of life and foam blowing agent
**Where:** §2, Table 1 · **Severity:** moderate · **Confidence:** low to medium

> "End-of-life collection and processing cause 0.10 kg CO2e per kg of appliance."

State the disposal route. If incinerated, the HPWH's 6 kg of foam alone would emit more than the 12 kg reported for its whole end of life. The blowing agent of the "Polyurethane foam" is not mentioned; if it is an HFC, releases could reach a few hundred kg CO2e per appliance.

### 17. Refrigerant assumptions need support
**Where:** §2, §5.3, §6 · **Severity:** moderate · **Confidence:** medium

> "default assumptions within the ranges of the IPCC inventory guidelines"

Cite the table used. As I recall, 70% recovery is toward the favourable end. Filling and installation losses are not mentioned. Say whether R134a is representative of current models, given the move to lower-GWP refrigerants. The recommendation on certified recovery is sensible but should be backed by a recovery sensitivity.

## Minor

| No. | Where and words | Problem | Confidence |
|---|---|---|---|
| 18 | Table 1: "Assembly electricity … 0.42" | Uses the Varnholt grid factor, but the plant's location is not given. | Medium |
| 19 | §1.1: "ISO 14040:2006 and ISO 14044:2006" | Cite the amendments too (14040: 2020; 14044: 2017 and 2020). | Medium |
| 20 | §1.1: "commissioned by the Varnholt Regional Energy Agency" | I see no authors, funding, competing interests or data availability statement (unless filed separately). Confirm the agency and manufacturers allow publication. | Medium |

## Effect of finding 2 on Table 5

Gas supply emissions (finding 3) are **not** included here; adding them would raise the gas figures and the reductions.

| Case | Gas heater | HPWH as drafted | Reduction | HPWH corrected | Reduction |
|---|---|---|---|---|---|
| Base | 13,564 | 8,275 | 39% | 8,982 | 34% |
| Electricity 0.20 | 13,564 | 4,493 | 67% | 5,200 | 62% |
| Performance factor 2.0 | 13,564 | 10,079 | 26% | 10,786 | 20% |
| Performance factor 3.0 | 13,564 | 7,071 | 48% | 7,778 | 43% |
| Gas efficiency 0.75 | 11,783 | 8,275 | 30% | 8,982 | 24% |

## What reproduced correctly

- Useful heat (7.85 kWh per day, 42.97 MWh) and final energy (17.19 and 66.11 MWh).
- Manufacture, delivery, energy use and end-of-life rows in Table 3.
- Table 3 totals, apart from 1 kg of rounding (the gas rows add to 13,563).
- The 87%, 98% and "about 2.5 times" statements, on the drafted figures.
- All Table 5 values, given the drafted base model.

## Limits of this check

I had only the draft. I could not check the bills of materials, ecoinvent values, monitoring data or Table 4.
