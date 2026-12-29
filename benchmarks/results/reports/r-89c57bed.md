# Check of the LCA of wooden (WB) and corrugated cardboard (CCB) fruit and vegetable boxes (Sustainability 2025, 17, 557)

## Basis of this check

- I used only the supplied text and tables. The figures (including 14 and 15), reference list, author statements and Appendix A are not in the copy. Some points about missing information may be partly answered there.
- I looked nothing up. Where a point rests on general knowledge or my own assumptions, it says so.
- **Severity:** Critical (undermines the headline comparison), Major (materially affects results, conclusions or reproducibility), Moderate (affects part of the study), Minor.
- **Confidence:** Certain (arithmetic or direct comparison of the text), High, Medium, Low.
- As requested, there is no recommendation on acceptance.

## The most important problems

1. The two result columns in Table 8 are linked by exact whole percentages in all nine categories (finding 1).
2. The 2,000 km distribution leg is never quantified, and in full it cannot fit inside the WB total (finding 2).
3. End-of-life modelling and allocation are not described (finding 3).
4. There is no usable inventory, and no contribution analysis at all for the CCB (findings 4 and 18).
5. Basic inputs contradict each other or are physically implausible: box masses and boxes per truck (findings 6 to 8).

---

## A. Results

### 1. The two columns of Table 8 do not look independent
- **Where:** §3.2, Table 8.
- **Quote:** "Non-carcinogenic human toxicity (kg 1,4 DCB) | 11,644.26 | 23,288.52"
- **Problem:** In every category, the larger value times a whole percentage gives the smaller value to the last printed decimal.

| Category | Larger × factor = smaller | Smaller value is |
|---|---|---|
| Global warming | 99,649.65 × 0.49 = 48,828.33 | WB |
| Terrestrial acidification | 308.99 × 0.68 = 210.11 | WB |
| Freshwater eutrophication | 14.00 × 0.23 = 3.22 | WB |
| Marine eutrophication | 11.60 × 0.05 = 0.58 | WB |
| Carcinogenic toxicity | 936.48 × 0.98 = 917.75 | CCB |
| Non-carcinogenic toxicity | 23,288.52 × 0.50 = 11,644.26 | WB |
| Mineral scarcity | 115.11 × 0.81 = 93.24 | CCB |
| Fossil depletion | 27,868.29 × 0.66 = 18,393.07 | WB |
| Water consumption | 1403.22 × 0.85 = 1192.74 | WB |

  Two separately built inventories would not be expected to do this. For the global warming pair alone, a chance match of this precision is roughly 1 in 70,000. It looks as if one column was calculated from the other, for example from rounded percentages read off a relative-results chart. I cannot tell which column, or exclude another cause. The authors need to show the original software output for both systems. Until then the comparison cannot be relied on.
- **Severity:** Critical. **Confidence:** Certain for the arithmetic; High that the columns are not independent results.

## B. System boundary and inventory

### 2. The distribution leg is missing or its treatment is not disclosed
- **Where:** §2.1(b), §2.2, §3.1.
- **Quote:** "Distribution: Transport of pre-packed fruit and vegetable products to the destination market."
- **Problem:** Distribution is inside the boundary and central to the functional unit. Yet no tonne-kilometres, fuel, refrigeration energy, refrigerant loss or split between fruit and packaging is given, and no result names it. The unit needs about 40 loads (434,783 / 10,920 = 39.8) over 2,000 km, or 80,000 loaded truck-km. Assuming 30–35 L diesel per 100 km and 2.68 kg CO2 per litre, exhaust CO2 alone is about 64–75 t. That exceeds the whole WB total of 48.8 t. So the full journey cannot be in that total. It was either left out or only partly assigned to the boxes, and the study says neither.
- **Severity:** Critical. **Confidence:** High.

### 3. End-of-life modelling and allocation are not described
- **Where:** §2.4.1 (Table 5), §2.4.2 (Table 7).
- **Quote:** "In addition, the allocation methods selected in the report should be detailed, and the study’s limitations should be identified."
- **Problem:** The paper states this requirement and then does not meet it. Only destination percentages are given. There is no statement of cut-off or substitution, of what recycling and energy recovery displace, of co-product allocation at sawmills and plywood mills, or of how CCB recycled content is treated. With 100% recycled input and 87% recycling at end of life, the CCB benefit could be counted twice. These choices can change the size and even the direction of differences.
- **Severity:** Critical. **Confidence:** High.

### 4. No usable life cycle inventory
- **Where:** §2.4.
- **Quote:** "This section describes the detailed inventory analysis for each material type of CCBs and WBs."
- **Problem:** Neither system has a table of materials, energy, water, chemicals, emissions and waste per box or per functional unit. UF resin, paint, electricity, the plywood-mill primary data and CCB manufacturing energy are absent. The results cannot be reproduced.
- **Severity:** Major. **Confidence:** High (the omitted figures might show some flows).

### 5. Biogenic carbon is never mentioned
- **Where:** Whole study, especially §3.1.1.
- **Quote:** "This category assesses the total GHG emitted during the product’s life cycle, measured in CO2 eq."
- **Problem:** Both systems are wood-based. Nothing says how CO2 uptake, release on combustion, storage in particleboard or methane are counted.
- **Severity:** Major. **Confidence:** High.

### 6. The wooden box has three different masses
- **Where:** Table 2, Table 3, §2.4.1.
- **Quote:** "Each truck transports 26,208 Pitufos®, which means a total load weight of 6.7 t"
- **Problem:** Table 2 gives 280 g per box. The sentence quoted implies 256 g (6.7 t / 26,208). Table 3 (tonne-km divided by distance) implies 126 g slats + 77.6 g plywood + 100 g MDF + 6.6 g steel = 310 g, before any paint or glue not already in these. A cutting loss could explain 310 against 280, but none is stated for the WB, and it would not explain 256.
- **Severity:** Major. **Confidence:** Certain that the figures differ.

### 7. The CCB mass does not fit its stated board
- **Where:** Table 2 and §2.4.2.
- **Quote:** "CCB | 300 × 200 × 100 | 100"
- **Problem:** The five listed layers total 975 g/m², before allowing for the extra length of flutes. An open tray of these dimensions needs at least 0.16 m² of board, so at least 156 g. Flaps and the 10% cutting loss add more. A 100 g box would use only about 0.10 m². Either the mass or the composition is wrong. If the composition is right, CCB material burdens are understated, which would favour the WB further.
- **Severity:** Major. **Confidence:** High (unless there are very large cut-outs, which are not mentioned).

### 8. 26,208 boxes cannot fit on one truck as described
- **Where:** §2.4.1, delivery transport.
- **Quote:** "Each truck transports 26,208 Pitufos®"
- **Problem:** At 280 × 190 × 110 mm these occupy about 153 m³, well above a semi-trailer (roughly 90 m³, general knowledge). On 26 pallets it is 1,008 boxes each, about 5.5 m high at 20 per layer. This works only if boxes travel flat or nested, which is not stated. The text also does not name this transport leg. The effect on tonne-km is probably small, but the logistics data are unreliable.
- **Severity:** Moderate. **Confidence:** High.

### 9. Truck loads exceed the stated capacity
- **Where:** §2.1(b) and Table 2.
- **Quote:** "Pallets/Truck 24 t" and "Trucks with Pitufo® WBs: 28,674 kg;"
- **Problem:** The table heading refers to a 24 t truck, while the text says "40 t load capacity". Loads of about 26.7 to 28.7 t exceed 24 t. In the EU, 40 t is usually the limit for the whole vehicle, not the cargo (general knowledge). More trips would then be needed.
- **Severity:** Moderate. **Confidence:** High for the inconsistency; Medium that the loads are over the legal limit.

### 10. The board specification is incomplete
- **Where:** §2.4.2, layer list.
- **Quote:** "Middle layer: Fluting, 100% recycled fibre, weighing 170 g/m2."
- **Problem:** Three of the five layers are called fluting. The text does not say which are corrugated (the middle one would normally be flat), what flute profiles are used, or what take-up factor applies. The board mass per m² therefore cannot be calculated.
- **Severity:** Moderate. **Confidence:** High.

### 11. The roundwood transport row is unexplained
- **Where:** Table 3.
- **Quote:** "Roundwood transport | 300 | 24 | 0.052923 | 23,010"
- **Problem:** It implies 176 g of roundwood per box, less than the 204 g of slats plus plywood made from wood. If it covers both, that is impossible. If it covers only poplar for plywood (a plausible 44% yield), the table should say so and say where pine haulage is counted (perhaps inside the ecoinvent sawn-timber data).
- **Severity:** Moderate. **Confidence:** High that it is unexplained; Low that it is an error.

### 12. The CCB boundary and inventory disagree on virgin fibre
- **Where:** §2.2(b), §2.4.2, Table 6.
- **Quote:** "such as forest harvesting, energy consumption of harvesting"
- **Problem:** The boundary includes forestry and kraft paper, but all five layers are modelled as 100% recycled. Table 6 shows about 12% primary fibre in the industry. How burdens of recycled fibre are assigned is not stated, and no other fibre mix is tested.
- **Severity:** Moderate. **Confidence:** High.

### 13. The two systems are not treated alike
- **Where:** §2.2 and §2.4.
- **Quote:** "Based on this reference bibliography [4,5,6,7,15,16,18], the corrugated board packaging (CCB) lifecycle scope has been set."
- **Problem:** WB data come partly from mills and manufacturers, CCB data largely from literature. A cutting loss, end-of-life transport and the electric/diesel forklift split are stated for the CCB only. CCB adhesives are excluded while WB resin is included. The WB delivery calculation uses 50 km and the CCB sheet transport 100 km, without justification.
- **Severity:** Moderate. **Confidence:** High that they differ; Medium that this biases the result.

### 14. Exclusions are unclear and not justified
- **Where:** §2.2(c), Table 3.
- **Quote:** "In addition, due to the comparative nature of this study, the input standards for both systems have been excluded."
- **Problem:** The meaning is unclear. No cut-off thresholds are given, and environmental significance is not tested. Paint transport is "Not considered" without a reason. Whether pallet production is included is not said.
- **Severity:** Moderate. **Confidence:** High.

## C. Method and ISO 14040/14044

### 15. Impact categories are incomplete and inconsistently listed
- **Where:** §2.3 against Table 8.
- **Quote:** "It includes the following impact categories:"
- **Problem:** Five are listed and nine reported. ReCiPe 2016 midpoint has 18 (general knowledge), and no reason is given for the selection. Land use, particulate matter, ozone formation and ecotoxicity are absent. Land use is especially relevant to wood against recycled board.
- **Severity:** Major. **Confidence:** High.

### 16. Method settings and data quality are missing
- **Where:** §2.
- **Quote:** "some process data from 2015 to 2023 has been considered."
- **Problem:** No LCA software, ReCiPe perspective, ecoinvent system model, dataset list or data quality assessment is given. The database is "ECOINVENT 3.9 databases" in §2.2 but "ECOINVENT v3.01" in Table 4.
- **Severity:** Major. **Confidence:** High.

### 17. No sensitivity, uncertainty or limitations analysis
- **Where:** §2 promises it; §3 and §4 do not contain it.
- **Quote:** "Furthermore, the interpretation should include a quantitative/qualitative assessment of uncertainty."
- **Problem:** There are no sensitivity, uncertainty, completeness or consistency checks and no limitations. ISO 14044 requires these checks, particularly for public comparative claims. Obvious tests include end-of-life method, box masses, recycled content, distance and destination country.
- **Severity:** Major. **Confidence:** High.

## D. Interpretation and conclusions

### 18. Explanations of the CCB results have no evidence
- **Where:** §3.2, §4.
- **Quote:** "this substantial difference is largely due to the higher energy consumption required for recycling paper and cardboard."
- **Problem:** §3.1 analyses contributions for the WB only. No CCB stage or process results are shown. The repeated attribution to CCB recycling energy, chemicals and water is therefore undemonstrated.
- **Severity:** Major. **Confidence:** High.

### 19. The global warming breakdown is not credible as written
- **Where:** §3.1.1.
- **Quote:** "The remaining processes refer to a comprehensive set of processes that individually contribute less than 0.1% each."
- **Problem:** The named shares total 33% (11 + 8 + 14). The other 67% would need at least 670 processes below 0.1% each. No transport process appears either. Table 3 and the 6,120 tkm delivery total 69,010 tkm. At an assumed 0.08–0.16 kg CO2e per tkm that is 5.5–11 t, over a tenth of the WB total.
- **Severity:** Major. **Confidence:** Certain for the arithmetic; Medium for the transport inference.

### 20. Conclusions go well beyond the results
- **Where:** Abstract, §4.
- **Quote:** "has demonstrated the advantages of wood as the most sustainable material for fruit and vegetable packaging, transport and logistics."
- **Problem:** The study compares two single-use boxes for one product and route, on nine environmental categories. It omits reusable plastic crates, which its own Introduction says can perform better. Economic and social sustainability are not assessed. No aggregation supports an "overall" ranking, and the WB is worse in two categories. The Abstract's "key impact criteria" are just those where the WB comes out lower.
- **Severity:** Major. **Confidence:** High.

### 21. The largest global warming contributor is mis-ranked, then dropped
- **Where:** §3.1.1 and §4.
- **Quote:** "the most significant contribution comes from electricity consumption in manufacturing factories (11%) and the steel used to staple the box parts (8%)."
- **Problem:** §3.1.1 gives ammonia 14%, more than either. There it is listed after electricity, which is called first, and in the Conclusions it is omitted.
- **Severity:** Moderate. **Confidence:** Certain.

### 22. The boxes are not the same size, and equivalence is not shown
- **Where:** Abstract, Tables 1 and 2.
- **Quote:** "where the same box size between WB and CCB is assessed and compared."
- **Problem:** Table 2 gives 280 × 190 × 110 mm for WB and 300 × 200 × 100 mm for CCB. Both are assigned a 2.3 kg actual load without a source. Equal strength, stacking, moisture resistance and product losses are not examined.
- **Severity:** Moderate. **Confidence:** Certain for the dimensions; High for the rest.

### 23. Judgements of size have no yardstick
- **Where:** §3.1.5, §3.2.
- **Quote:** "Although the levels are very low for both types of packaging, the WB has a slightly higher impact."
- **Problem:** Without normalisation there is no basis for calling values low or negligible. The mineral gap called slight is 23%. Differences are called significant without any uncertainty analysis. The §3.1.5 remarks on extractors and worker protection concern workplace exposure, which these results do not measure.
- **Severity:** Moderate. **Confidence:** High.

### 24. Acidification results suggest an outdated electricity mix
- **Where:** §3.1.2, Table 4.
- **Quote:** "the process with the most significant impact is the production of electricity in coal-fired thermal power plants, with 22% of total SO2eq emissions."
- **Problem:** The base year is 2022, when coal gave only a few per cent of Spain's electricity (general knowledge). Forklift electricity is sourced to "OECD/IEA 2015". The dataset year should be checked.
- **Severity:** Moderate. **Confidence:** Medium.

### 25. Goal statement and critical review are incomplete or unverifiable
- **Where:** §2 and §2.1.
- **Quote:** "this study has been reviewed by a panel of three international experts, fulfilling the requirements established by the standard ISO 14044:2006 (see Appendix A)."
- **Problem:** The goal omits intended application, audience, commissioner and whether public comparative claims are intended. I could not see the review. The gaps in findings 3 and 17 are hard to reconcile with the statement of fulfilment.
- **Severity:** Moderate. **Confidence:** Medium (Appendix A not seen).

### 26. The literature account contradicts itself
- **Where:** §1 and §3.2.
- **Quote:** "Today, only four studies have analysed wooden packaging [5,6,9,17,18]." and "The last study on wooden packaging was carried out in 2013 [5]."
- **Problem:** Five references are given for four studies. §3.2 then presents refs 48 and 49, both said to include wooden boxes, as "more recent". It also cites ref 10 as favouring WB over CCB, although ref 10 is not among the wood studies listed.
- **Severity:** Moderate. **Confidence:** High for the internal conflict; the references themselves were not checked.

## E. Smaller errors

| # | Where | Quote | Problem | Severity | Confidence |
|---|---|---|---|---|---|
| 27 | §3.2 | "0.58 kg P eq. in the marine environment" | Should be kg N eq. | Minor | Certain |
| 28 | §3.2 | "27,878 kg oil eq. for the CCB" | Table 8 gives 27,868.29 | Minor | Certain |
| 29 | §2.1(b) | "Trucks with CCBs: 26,616 kg." | 25,116 + 500 + 1,092 = 26,708 kg. It seems 1,000 kg was used for the boxes, while the WB total uses the unrounded mass | Minor | Certain |
| 30 | §2.3, §3.1.3 | "measured in PO4 eq." | Table 8 uses kg P eq. | Moderate | Certain |
| 31 | §2.3 | "measured in “human toxicity units”" | Table 8 uses kg 1,4-DCB. The abiotic depletion definition is also unlike the ReCiPe categories reported, so confirm which method was run | Moderate | Certain |
| 32 | §3.1.6 | "kBOE or kilo barrel of oil equivalent" | The results are in kg oil eq. A kBOE is a thousand barrels | Minor | Certain |
| 33 | §2.4.1 | "give a total of 520 kg per pallet" | 520 kg is per truck | Minor | Certain |
| 34 | §2.1(b) | "approximately 500 kg (at almost 20 kg per pallet)" | §2.4.1 uses 20 kg and 520 kg | Minor | Certain |
| 35 | §2.1(b) | "an average of 420 Pitufo® fit on both WBs and CCBs in the total truckload" | 420 is per pallet; the truckload is 10,920 | Minor | High |
| 36 | §2.2 and §2.4.2 | "low-density polyethylene film" | Later called "polystyrene film" | Minor | Certain |
| 37 | §2.2 and §2.4.2 | "flexographic inks" | Later "Screen printing inks (water-based)" | Minor | High |
| 38 | §2.1, §2.2 | "cutting of MDF bottoms (and sides and ends)" | Conflicts with "plywood for the fronts and sides" | Minor | High |
| 39 | §2.4.1 | "Unitary process for the painting of fronts and sides;" | Earlier it is the MDF boards (bottoms) that are painted. MDF mass is also unchanged after up to four coats | Minor | Medium |
| 40 | Table 4 | "Full load power \| 2.3 l/h \| 4.1 kW" | 2.3 l/h is fuel use, not power. Load capacity has one value and no unit. Numbers of trips are not given | Minor | Certain |
| 41 | Table 5 | "according to the country of production" | Germany is the destination, not the production country | Minor | High |
| 42 | Tables 5 and 7 | "Unknown \| 0% \| 19.3%" | No data year; handling of the unknown share not stated; categories differ between the tables; unclear whether disposal was removed before totalling 100% | Minor | Medium |
| 43 | §3.2 | "1,4 CDB" | Should be DCB (also "kg CU eq." for Cu). Several values are cut off rather than rounded (99,649; 23,288; 1192; 917) | Minor | Certain |
| 44 | Abstract | "despite being single-use packaging systems" | Both systems are single-use, so the contrast makes no sense | Minor | High |
| 45 | §2.1(a) | "70% of exports are destined for France and Germany" | With Germany at about 35%, France may be equal, so calling Germany the main market needs the figure to support it | Minor | Low |

## Checked and found consistent

- Box count: 1,000 t / 2.3 kg = 434,783.
- Boxes per truck (420 × 26 = 10,920), fruit load (25,116 kg) and WB truck total (using 500 kg of pallets).
- Table 3 totals per functional unit, and the 6,120 tkm multiplication.
- Eight trucks for CCB sheets.
- Sums and percentages in Table 6; column totals in Tables 5 and 7.
