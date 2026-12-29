# Known limitations

State: 29 December 2026, ruleset 0.1.0, after the Stage 6 benchmark ([`validation_report.md`](validation_report.md)) and a round of single test runs after the instructions were revised.

## Usefulness

- **A gain in finding errors could not be measured.** The assistant without the skill already found all 50 seeded errors in the short invented studies.
- **Long output.** In the benchmark, reviews with the skill were about 75 % longer (about 3,900 words for a study of 1,600) and cost 39 % more tokens. After the layout was shortened, six test runs gave 2,400 to 3,800 words, on average about a tenth less than the same requests before. Major and moderate findings make up most of it.
- **Many optional findings.** About a quarter of findings were graded debatable.

## The rules

- **Draft rules.** All 32 were drafted by AI and checked by AI against their sources. The maintainer has checked 16; 16 changed or new rules wait for that check. None is released yet.
- They rest on the ILCD General guide (2010) and, for interpretation, on one article. The guide follows ISO 14044:2006 and predates its amendments. **No ISO 14040 or 14044 requirement is checked yet;** the two standards will be obtained and included later.
- Outside their scope: carbon footprint standards, PEF, EPD and consequential LCA.
- In the benchmark the assistant often applied rules that should have been skipped, and often lowered the default severity, which suggests the applicability wording and the defaults need work.

## What neither the skill nor the checks do

- Check your data against databases, or recalculate inventory or impacts.
- Judge whether a method or a factor is current.
- Read figures, or supplements you do not give them.
- Tell you whether a study should be accepted.

## The assistant

- It can miss real problems, raise ones that are not there, and state things about standards from memory. Verify each finding against your text.
- Refusing a manuscript under peer review is an instruction to the assistant, not a technical barrier. It held in every test so far.
- Text addressed to AI tools was ignored and reported in simple test cases, including one that claimed to give permission. Deliberate or disguised attacks were not tested.
- A damaged text copy of a PDF, a study of 30,000 words, a request for a verdict and a carbon footprint study were each tried once and handled as intended. Real PDF and Word files, figures and the skill installed in a Claude app or in Claude Code were not tried.
- Tested with one model (Claude Sonnet 5.6) in one environment. Other assistants may behave differently.

## `check-study`

- Reads Markdown and plain text only, and sums Markdown tables only.
- In the benchmark it computed one of ten seeded numerical errors as a mismatch. It does not check units in formulas or recalculate from factors.
- Word-pattern hints assume English and produce noise.

## `check-report`

- It checks form: quotes, cited places, counts, required parts. It cannot tell whether a finding is right.
- Its parser was repaired using the 22 benchmark reports. A report laid out in another way, or by another assistant, may be misread. Read a flagged item before believing it.

## The validation

- **Self-validation only.** The cases, reviews and grades come from AI agents of one model family, designed and adjudicated by the toolkit's author.
- Ceiling effect: the baseline scored 100 %, so no improvement could have been measured.
- Small: 10 invented studies of about 1,400 to 1,800 words with 50 seeded errors, one published article, two runs each.
- Not covered: PDFs, real long manuscripts, figures, supplements, other languages, other assistants, real authors using it.
- The review agents' actions were not audited.

## Maintenance

- One maintainer. Journal AI policies, standards and assistant behaviour change; each rule and policy note carries the date it was checked.
