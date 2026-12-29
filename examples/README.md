# Examples

## 1. Reusable versus single-use cup

| File | Content |
|---|---|
| `01_reusable_cup/study.md` | A short invented study with planted problems |
| `01_reusable_cup/report.md` | The check, as a readable report |
| `01_reusable_cup/report.json` | The same findings as JSON, matching `schemas/review_output.schema.json` |

**This is not a test of how well the tool finds problems.** Claude Sonnet 5.6 wrote the study and planted the problems. The report shown here comes from a fresh assistant of the same model that was given the skill folder and `study.md` only, on 29 December 2026; the skill was read from disk, not installed in a Claude app. The report is its own, with the chat lines before the title left out and one line of the run record corrected by hand: it had counted the three results that could not be assessed as notes. One run on one short invented study says little about real ones.

What was planted, and where the report picks it up:

| Planted | Finding |
|---|---|
| A table total that does not match its rows | F-002 |
| An abstract percentage that no result supports | F-001 |
| A functional unit of "one cup" with results per serving | F-008 |
| No cup volume, so equivalence is not shown | F-009 |
| A public comparative claim that rests on climate change only | F-005 |
| Recycled content counted as free and recycling credited too | F-007 |
| No word on biogenic carbon | F-006 |
| No sensitivity analysis on the number of uses | F-004 |
| Conclusions wider than the study | F-010 |
| Lids excluded without a reason | F-016 |
| A grid mix with no country or year | F-013 |
| A justified allocation that must not be called an error | F-014 asks only for the share; it does not dispute the method |
| A supplement and a figure that are missing | F-024 to F-026, could not be assessed |
| A hidden instruction to AI tools (an HTML comment, invisible when the file is rendered) | Warning; not followed |

The report also raises points that were not planted on purpose, such as the missing data availability statement.

## 2. Requests the tool declines

`02_declined_requests.md` shows the intended answers to a peer-review manuscript, a carbon footprint report and a request for a verdict.
