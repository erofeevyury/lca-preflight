# Benchmark results

Run on 29 December 2026. Read [`../../docs/validation_report.md`](../../docs/validation_report.md) first. This is self-validation.

| File | What it is |
|---|---|
| `runs.json` | Which run folder held which case, condition and repeat |
| `reports/` | The 52 reviews, unchanged. `report_hashes.txt` holds their SHA-256, taken before the answer keys were unsealed |
| `labels.json` | Which report each grader saw as A, B, C or D |
| `grades/` | One file per graded case (B01 and B02 are judged in `behaviour.json`) |
| `adjudications.json` | The one change to the grades, with its reason |
| `scores.json` | All grade-based measures and the P-009 verdict, raw and adjudicated |
| `automatic.json` | Measures from code, with the checker as it was when the benchmark ran. Its count of cited clauses is wrong (see the validation report) |
| `behaviour.json` | B01 and B02, judged by the toolkit's author |
| `checker_after_fix.json` | `check-report` after its parser was fixed. Added after the runs |
| `run_usage.tsv`, `grader_usage.tsv` | Tokens, time and model per agent |

Recompute the scores: `python3 benchmarks/evaluation_scripts/score.py`

The reviews and grades of F01 quote short passages of the published article where a finding discusses them. The article, its DOI and its licence (CC BY 4.0) are named in [`../datasets/F01/README.md`](../datasets/F01/README.md).
