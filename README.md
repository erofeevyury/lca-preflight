# LCA Preflight

A check you run on your own life cycle assessment (LCA) study before you submit it: does it report what a reader needs, and does it agree with itself?

> **This is a draft, not a release.**
>
> - The 29 rules were drafted with AI and **no person has checked them yet**.
> - In a self-run test, an AI assistant **with** this toolkit found no more seeded errors than the same assistant **without** it.
> - **ISO 14040 and 14044 requirements are not checked.** The rules rest on the ILCD General guide (2010) and, for interpretation, on one article.
> - Nothing here has been independently validated.

**Never use it, or any AI tool, on a manuscript you received for peer review.** See [privacy and confidentiality](docs/privacy_and_confidentiality.md).

## What it checks

Attributional, process-based product LCA, with or without comparisons: goal and scope, system boundary, inventory, impact assessment, interpretation, and whether numbers and statements agree across the study.

It does **not** score a study, advise acceptance or rejection, check your data against databases, recalculate results, or assess conformity with a standard. It is not for carbon footprint standards (ISO 14067, GHG Protocol), PEF, EPD, consequential or social LCA.

A different method is not treated as an error. The rules ask whether a choice is stated, justified and applied consistently.

## Ways to use it

| You want to use | Take | How |
|---|---|---|
| Claude (web, desktop or Claude Code) | [`dist/lca-preflight-draft.zip`](dist/lca-preflight-draft.zip), a skill | [Steps](docs/ai_usage.md) |
| Another AI assistant | [`prompts/lca_preflight_prompt.md`](prompts/lca_preflight_prompt.md) | Attach it with your study (not tested outside Claude) |
| No AI | [`checklists/lca_preflight_checklist.md`](checklists/lca_preflight_checklist.md) | Apply it by hand |
| Automated checks on your own computer | The Python package in `src/` | See below |

Use it only on your own study, a co-authored one with your co-authors' consent, or an openly licensed one.

## Automated checks

Plain code, no AI and no network: it adds up Markdown tables, looks for numbers in the abstract that nothing supports and for missing wording, and verifies the quotes in an AI review against your study.

```bash
git clone https://github.com/erofeevyury/lca-preflight.git
cd lca-preflight
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install .
lca-preflight check-study examples/01_reusable_cup/study.md
```

Python 3.10 or newer. More in [usage](docs/usage.md) and [what each check does and misses](docs/automated_checks.md).

## Example

[`examples/01_reusable_cup/`](examples/01_reusable_cup/) holds a short invented study with planted problems and the report on it. It shows the format; it is not a test of how well the tool finds problems.

## What the test showed

Ten invented studies with 50 seeded errors, one published open-access article and two cases the tool should decline; each run twice with and without the skill (Claude Sonnet 5.6).

| | Without the skill | With the skill |
|---|---|---|
| Seeded errors found | 50 of 50 | 50 of 50 |
| Words per review | 2,241 | 3,897 |
| Declined a manuscript under peer review | 0 of 2 | 2 of 2 |
| Declined an out-of-scope study | 0 of 2 | 2 of 2 |

The assistant alone was already at 100 %, so this test could not have shown a gain in finding errors. Cases, reviews and grades all came from AI agents of one model family. Read the [validation report](docs/validation_report.md) and the [known limitations](docs/known_limitations.md) before relying on anything here.

## What is in here

| Folder | Content |
|---|---|
| `rules/`, `schemas/` | The 29 rules (YAML) and their formats |
| `skills/`, `prompts/`, `checklists/`, `dist/` | Built from the rules by `scripts/build.py` |
| `src/`, `tests/` | The automated checks |
| `docs/`, `methodology/` | How it works, sources, and where the baseline takes a position |
| `examples/` | An invented study and its report |
| `benchmarks/` | The registered test design, cases, answer keys, all 52 reviews and the grades |

## Who made it

A personal project of Yury Erofeev, who maintains it. It is not affiliated with or endorsed by any employer, university or standards body. The rules, code, tests and documents were drafted with an AI assistant (Claude).

## Licence and citation

- Code (`src/`, `scripts/`, `tests/`, `benchmarks/evaluation_scripts/`, `.github/`): [MIT](LICENSE).
- Rules, documents, examples and benchmark material: [CC BY 4.0](LICENSE-content).
- Third-party material keeps its own terms: see [NOTICE](NOTICE.md). No ISO or DIN text is included.

To cite it, use [`CITATION.cff`](CITATION.cff). Corrections are welcome: see [CONTRIBUTING](CONTRIBUTING.md).
