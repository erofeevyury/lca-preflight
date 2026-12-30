# Automated checks

LCA Preflight has two kinds of checking. Keep them apart.

| | Automated checks (this page) | Review by an AI assistant (the skill or prompt) |
|---|---|---|
| How | Plain code: arithmetic, text search, comparison with the rules | A language model reads the study and applies the rules |
| Same input, same output | Yes | No |
| Sends your text anywhere | No | To whichever assistant you use |
| Can judge a methodological choice | No | It can argue about it; you decide |
| What a result means | Something to look at | A claim to verify against the study |

A mismatch or hint is not an error. A table may leave rows out on purpose, two methods may give different totals, and a word search cannot tell what a sentence means. Read the place in your study before you change anything.

[`validation_report.md`](validation_report.md) reports a self-run test.

## What is checked, and by what

| Topic | What the code does | What is left to the assistant or to you |
|---|---|---|
| Unit consistency | Finds a table of numbers with no unit, a column with a total that mixes units, and CO2 written without "equivalents" | Whether a unit is the right one |
| Percentage totals | Finds shares that do not come to 100% within rounding | Whether the shares mean what the text says |
| Numerical summation | Finds column and row totals that differ from their parts by more than rounding | Whether a difference is an error |
| Functional unit | Finds differently worded functional units, and a result "per" something the functional unit does not name | Whether two wordings mean the same |
| Reference flow | Finds differently worded reference flows | Whether the flow fits the functional unit |
| Table consistency | Finds references to a table or figure that has no caption, and says which tables it could not read | Whether tables, figures and supplement agree |
| Numbers across sections | Compares percentages and CO2 masses in the abstract, summary and conclusions with the text and tables | Whether a number that was found is the right one |
| Missing methodological information | Lists topics for which no related word appears | Whether a topic that does appear is handled well |
| Missing source information | Finds databases, methods and software named without a version or year, an unnamed database, and GWP without an IPCC report | Whether the source is suitable |
| Repeated or conflicting statements | Finds repeated sentences, two system boundaries or two modelling approaches, and burden-free recycled input beside credits | Whether they really conflict |
| Invalid rule metadata | `scripts/build.py` stops on a rule that does not match `schemas/rule.schema.json` | Whether a rule is scientifically sound |
| Invalid review output | `check-report` checks a JSON report against its schema and reads the Markdown format | Whether a finding is right |

It also lists HTML comments, invisible characters and text that reads like an instruction to an AI tool.

## `check-study`

Reads one Markdown or plain-text file. Kinds: **mismatch** is computed from your own numbers; **hint** comes from a word pattern.

| ID | Kind | Raised when |
|---|---|---|
| `table-sum` | mismatch | A column does not add up to its "Total" or "Sum" row. Subtotals, section totals and "of which" rows are allowed for: a total is reported only if no such reading fits it |
| `row-sum` | mismatch | The last column is headed "Total" and a row does not add up to it. Share columns, and columns that may repeat others (a subtotal, "A1-A3"), are allowed for |
| `share-total` | mismatch | A column of shares does not come to 100% |
| `no-unit` | hint | A table of numbers shows no unit anywhere near it |
| `mixed-units` | hint | A table has a total row and one column mixes units |
| `summary-number` | hint | A percentage or CO2 mass in the abstract, summary or conclusions is not in the text or tables and cannot be derived from them. The difference between two totals counts as derived, and "about 5,300" may be rounded. Masses are read in mg, g, kg, t, Mg, kt, Mt and Gt; "MT" is not, as it can mean a metric tonne or a million tonnes |
| `fu-statements`, `reference-flow-statements` | hint | The functional unit or reference flow is worded in more than one way |
| `result-basis` | hint | Something is given "per" a thing the functional unit does not name |
| `missing-table-or-figure` | hint | "Table 3" or "Figure 2" is referred to, but the file has no such caption. A caption starts a line: "Table 3." or, at the start of a paragraph, "Table 3 Results" |
| `no-wording` | hint | No related word for one of 22 topics (goal, functional unit, boundary, data quality, sensitivity and so on) |
| `no-version` | hint | A named database, method or program has no version or year next to it |
| `unnamed-database` | hint | "A commercial database" and similar, with no name |
| `gwp-without-report` | hint | GWP is used but no IPCC assessment report is named |
| `co2-without-eq` | hint | A mass is written as CO2, not CO2-equivalents. Text such as "CO2 or CO2e" is left alone |
| `two-boundaries`, `two-approaches` | hint | More than one system boundary, or both attributional and consequential, are mentioned |
| `cutoff-and-credit` | hint | Burden-free recycled input and credits or substitution are both mentioned |
| `repeated-sentence` | hint | A sentence of ten words or more appears twice. A repeated paragraph is reported once |
| `hidden-comment`, `invisible-characters`, `ai-instruction` | hint | Text a reader would not see, or that addresses an AI tool |

**Rounding.** Each number is taken as accurate to half a unit of its last digit. A total passes if it differs from the sum of its parts by no more than all those half units together.

**Not summed, and said so.** A total labelled with words such as "excluding", "biogenic" or "only"; a column with a cell that is not a plain number (a range, "<0.1"); numbers written with a decimal comma. Columns of years, IDs or units, and columns headed "mean", "ratio", "factor", "change" and similar, are not summed; a note names them. "Climate change" and "land use change" are impacts and are summed.

The arithmetic here covers Markdown tables only. [QEDCheck](https://github.com/qedcheck/qedcheck) is a fuller arithmetic and statistics checker for LaTeX, CSV and PDF. Version 0.1.3 did not read Markdown or Word, which is why these checks exist.

## `check-report`

Compares an assistant's review (Markdown or JSON) with your study, your supplements and the rules. It catches what a model can get wrong in a way code can prove.

| ID | Kind | Raised when |
|---|---|---|
| `quote-not-found` | problem | A quoted passage is not in the study or supplement |
| `no-evidence` | problem | A finding has neither a quote nor a list of where the reviewer looked |
| `source-not-listed` | problem | A finding cites a place that its rule does not list |
| `rule-not-accounted`, `rule-listed-twice`, `unknown-rule`, `finding-without-rule` | problem | A rule was silently dropped, listed twice or invented |
| `repeated-finding-id`, `count-differs` | problem | The report contradicts itself |
| `severity-not-note`, `category` | problem | A field breaks the report rules |
| `judgement-not-marked` | problem | A finding that needs your judgement is not flagged |
| `nonconformity-without-ilcd`, `ilcd-not-claimed` | problem | ILCD is applied to a study that does not claim it |
| `iso-requirement` | problem | The report says what ISO requires. No ISO text was checked |
| `verdict-or-score` | problem | The report gives an accept or reject view, or a score |
| `instruction-not-reported` | problem | The study holds an instruction to an AI tool and the report gives no warning |
| `schema` | problem | A JSON report does not match `schemas/review_output.schema.json` |
| `severity-differs`, `no-source`, `incomplete-finding` | note | Worth a look |
| `iso-conformity`, `no-status-line`, `other-ruleset`, `no-limits`, `no-ai-statement` | note | Something the report should state |

A report that passes can still be wrong. A quote can be real and not support the finding, and a missed problem leaves no trace.

## Known failures

Tests in `tests/` hold these in place, so a change in behaviour shows up.

| Case | Result |
|---|---|
| A wrong percentage that happens to equal another number derived from the tables | Missed |
| A percentage computed from rows the sentence does not name | False alarm |
| "Per serving" where the functional unit says "one hot drink" | False alarm |
| A parent row listed above its parts ("Make", then "Steel" and "Aluminium") | False alarm |
| A wrong total that equals the sum of one section of the table | Missed |
| A caption on the same line as other text (two columns in text taken from a PDF) | Reported as missing |
| "No sensitivity analysis was done" | Counts as mentioned, so no hint |
| A topic described without the expected words | False alarm |
| Tables as images, as aligned text or in HTML | Not summed (a note says so when the code can tell) |
| A real quote that does not support the finding | Passes |
| Text that is not in English | Word searches fail; "Total" rows and "Table" captions are not recognised |
| "1,250" meant as one and a quarter | Read as one thousand two hundred and fifty |
| Tables numbered like "Table A.1" | Summed, but not matched with their references |
| Numbers written as words ("sixty per cent") | Not read |
| A review laid out unlike the reports the reader was built on | May be misread. In the benchmark this caused false alarms until the reader was fixed |

## Input safety

The tool reads the files you name and writes only to the screen. It runs no code from them, opens no network connection and keeps nothing. Files over 2 MB, binary files and files that are not UTF-8 are refused. Control and invisible characters are removed from everything shown, including labels and IDs taken from your files.
