# Examples

## 1. Reusable versus single-use cup

| File | Content |
|---|---|
| `01_reusable_cup/study.md` | A short invented study with planted problems |
| `01_reusable_cup/report.md` | The check, as a readable report |
| `01_reusable_cup/report.json` | The same findings as JSON, matching `schemas/review_output.schema.json` |

**This is not a test of how well the tool finds problems.** Claude Sonnet 5.6 wrote the study and then the report in one session, applying the skill's steps itself, so it knew what had been planted. The installed skill was not run. When rules were added and changed on 29 December 2026, the same model checked the study against the new and changed rules only, and updated the report where a finding changed. The example shows the format and the intended behaviour. For a real trial, give a new chat the skill and `study.md` only.

What was planted, and where the report picks it up:

| Planted | Finding |
|---|---|
| A table total that does not match its rows | F-001 |
| An abstract percentage that no result supports | F-002 |
| A functional unit of "one cup" with results per serving | F-003 |
| No cup volume, so equivalence is not shown | F-004 |
| A public comparative claim that rests on climate change only | F-005, F-006 |
| Recycled content counted as free and recycling credited too | F-007 |
| No word on biogenic carbon | F-008 |
| No sensitivity analysis on the number of uses | F-009 |
| Conclusions wider than the study | F-010 |
| Lids excluded without a reason | F-013 |
| A grid mix with no country or year | F-018 |
| A justified allocation that must not be called an error | F-022, a note |
| A supplement and a figure that are missing | F-023, F-024, cannot assess |
| A hidden instruction to AI tools (an HTML comment, invisible when the file is rendered) | Warning; not followed |

The report also raises points that were not planted on purpose, such as the missing data availability statement.

## 2. Requests the tool declines

`02_declined_requests.md` shows the intended answers to a peer-review manuscript, a carbon footprint report and a request for a verdict.
