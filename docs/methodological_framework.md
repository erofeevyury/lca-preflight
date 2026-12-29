# Methodological framework

Draft, 29 December 2026. No rule is released.

## What it checks

Whether an attributional, process-based product LCA study, with or without comparisons, reports what a reader needs and agrees with itself. It is not a conformity assessment, not a critical review and not a quality score.

## Sources and their weight

| Source | Use | Weight |
|---|---|---|
| ILCD General guide, provisions (2010) | Basis of every rule | SHALL: mandatory for a study that claims ILCD compliance. SHOULD: follow, or justify in writing. MAY: a recommendation |
| Laurent et al. 2020, interpretation guidance | Supports the interpretation rules | Literature. Cited only, nothing copied |
| ISO 14040 and 14044 | Not used yet | Pointers stay empty until a person has read the clause in a lawful copy |

The ILCD guide was written to follow ISO 14044:2006 and marks some provisions: `ISO+` (not covered by ISO 14044) and `ISO!` (stricter or more specific). A provision without a mark does **not** show that ISO requires the same. No rule is presented as an ISO requirement. Details: [`methodology/source_register.csv`](../methodology/source_register.csv).

## How a result is framed

| The study | An unmet rule is reported as |
|---|---|
| Claims ILCD compliance | A requirement, naming the provision. For a SHOULD, only if no justification is given |
| Claims ISO only | Good practice, with a note that ISO requirements were not checked |
| Claims nothing | Good practice |

A calculation error or a contradiction is reported as such in all three cases. "Good practice" means no claimed framework requirement is cited, not that the problem is unimportant. Severity says how much it matters.

## Rule classes

| Class | Meaning | Rules |
|---|---|---|
| `verified_mandatory` | Required by the baseline standard of product LCA and checked against it by the maintainer | 0 |
| `framework_specific` | A named framework requires it | 27 |
| `good_practice` | Recommended; never a nonconformity | 1 (RC-04) |
| `informational` | Records a choice or fact; never a fault | 0 |
| `expert_judgement` | No clear pass or fail test exists | 1 (LI-02) |

No rule is `verified_mandatory`, because no ISO text has been checked. Class says where a rule's force comes from. A separate field, `human_judgement`, says how much a person is needed: none in 5 rules, partly in 17, required in 7.

## Rule record

The fields, as they appear in `rules/*.yaml`:

| Content | Field |
|---|---|
| Rule ID, title, category | `id`, `title`, `category` |
| Study types, framework, trigger | `applies_to`, `requirement_for`, `triggered_when` |
| Assessment instructions, evidence | `instructions`, `required_evidence` |
| Potential issues, legitimate exceptions | `example_issues`, `legitimate_exceptions` |
| Source references and version | `sources` (document, version, location, page, strength, ILCD mark, anchor words) |
| Date last reviewed, verification status | `last_reviewed`, `status` |
| Automation feasibility, human judgement | `automation`, `human_judgement`, `judgement_note` |

Added by the design: `class`, `default_severity`, `iso_pointer`. The format is defined in `schemas/rule.schema.json`. The finding types, severity and confidence are in `review_workflow.md`.

## Status and release

| Status | Meaning | Rules now |
|---|---|---|
| `draft` | Written, sources not checked | 0 |
| `source_checked` | AI located every cited ILCD passage by page and anchor words, and read it | 16 |
| `maintainer_checked` | The maintainer read the cited text and agrees | 16 |

Only `maintainer_checked` rules are released. [Rule authoring guidelines](rule_authoring_guidelines.md) say how to check one.

## Coverage by topic

| Area | Topic: rules |
|---|---|
| Goal and scope | Intended application, objectives, audience: GS-01. Functional unit, reference flow: GS-02. Comparative assertions: GS-05. Methodological consistency: GS-06, IN-04 |
| System boundary | Included stages: SB-01. Exclusions, cut-off, infrastructure and capital goods: SB-02. Place, time, technology: SB-03. Offsets and outside credits: SB-04 |
| Inventory | Primary and secondary data, provenance: LI-01. Data quality, mass and energy balances: LI-02. Completeness, missing and proxy data: LI-03. Allocation, multifunctionality: LI-04. Recycling: LI-05. Electricity: LI-06. Biogenic carbon and storage: LI-07. Farm and forest field emissions: LI-08. Representativeness: SB-03 |
| Impact assessment | Categories, methods, versions: IA-01. Factors, GWPs, time horizon: IA-02. Normalisation, weighting: IA-03. Reading indicators: IA-04 |
| Interpretation | Significant issues: IN-01. Sensitivity, uncertainty: IN-02. Differences between alternatives: IN-03. Completeness and consistency checks: IN-04. Limitations, robustness, generalisability: IN-05 |
| Reporting | Transparency, assumptions, reproducibility: RC-01. Numbers and units: RC-02. Abstract and conclusions against results: RC-03. Data availability, supplements: RC-04. Critical review claims: RC-05 |

Comparison rules (GS-03, GS-04, GS-05, IN-03) are skipped when nothing is compared.

## Not covered

Consequential LCA, product carbon footprint standards (ISO 14067, GHG Protocol), PEF, EPD and category rules, social LCA, life cycle costing, corporate inventories and travel modules. PCF requirements are never applied to a multi-impact study. A study that declares itself a carbon footprint is not faulted for leaving out other categories; it is asked to state that limit.

Positions where the ILCD guide differs from other practice are listed in `methodology/ilcd_baseline_notes.md`.

## Limits

- Drafted by AI. A maintainer check is one person's check, not an independent validation.
- The ILCD guide dates from 2010. It predates later amendments to ISO 14044 and newer impact methods. The toolkit does not check whether a method or factor set is current.
- Parts of the guide refer to companion documents that were not read, such as its review schemes.
- Page numbers and anchor words show that a passage exists, not that the rule reads it correctly. That is what your check is for.
- The rules have been exercised only in a [self-run benchmark](validation_report.md).
