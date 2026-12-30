# Using the automated checks

For the review by an AI assistant, see `ai_usage.md`. What each check does and misses: `automated_checks.md`. Installing: `installation.md`.

**Use only your own study, a co-authored one with your co-authors' consent, or an openly licensed one.** These checks run on your computer, but the AI review they accompany may not.

## 1. Make a text copy

The checks read Markdown or plain text in UTF-8.

| Your study is in | Run |
|---|---|
| Word | `pandoc study.docx -t gfm -o study.md` |
| LaTeX | `pandoc main.tex -s -t gfm -o study.md` (`-s` keeps the abstract) |
| PDF | Not read. Use the Word or LaTeX source |

Conversion can lose things. Table captions and numbers may move or vanish (pandoc drops LaTeX table numbers; their captions are still read for units), a table with merged cells may become HTML (not summed), and hidden text or comments may not survive. Line numbers in the results refer to `study.md`.

## 2. Check the study

```bash
lca-preflight check-study study.md
```

From the invented example `examples/01_reusable_cup/study.md` (shortened):

```text
MISMATCH table-sum  [line 39 · Table 2 · RC-02]
         Table 2, column "Reusable cup": the rows add to 19.0, but "Total" says 21.0. 3.2 + 0.8 + 16.0 + (-1.0) = 19.0
HINT     summary-number  [line 7 · RC-03]
         "60%" under "Abstract" does not appear elsewhere in the study and does not follow from the tables' totals. Check where it comes from.
...
1 mismatch, 17 hints.

Note: Figures, images and equations are not read. Nothing is compared with databases or recalculated.
```

The code in brackets, such as `RC-02`, is the rule. Read the **Note** lines: they say what was not checked.

## 3. Check an AI review

Save the assistant's report as `report.md` (or `report.json`), then:

```bash
lca-preflight check-report report.md --study study.md
lca-preflight check-report report.md --study study.md --supplement s1.md --supplement s2.md
```

Give it the same files the assistant saw. If a quote in the report is not in them, you get:

```text
PROBLEM  quote-not-found  [line 33 · F-002 · RC-03]
         This quote is not in the study word for word.
         > We used primary data for every process.
```

A quote can fail because the assistant invented or reworded it, or because it read a different copy of your file (a PDF, say). Compare before you discard the finding.

## Output and exit codes

Add `--json` for machine-readable output. The same input gives the same output.

| Exit code | Meaning |
|---|---|
| 0 | Nothing beyond notes. **Not** a statement that the study is good |
| 1 | Something to look at |
| 2 | The check could not run; the message says why. A fault in the tool also ends with 2 and asks you to report it |

## A routine before you submit

1. Run `check-study` and settle the mismatches and hints.
2. Run the AI review.
3. Run `check-report` on what it returns and set aside findings it shows to be unsupported.
4. Decide each remaining finding yourself.
