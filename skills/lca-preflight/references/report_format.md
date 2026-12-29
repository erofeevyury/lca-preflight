# Report format

## Markdown report (default)

Use these parts in this order. Keep each finding short.

**Title:** `LCA Preflight report`, then the status line from the rule index.

**Run record**, as a two-column table: tool and ruleset version; date; assistant and version, as far as you know them; material given and material missing; permission (own study, co-authored with consent, or openly licensed); profile (comparison, public claim, claimed frameworks); number of findings by severity and number that could not be assessed.

Under it: "No score and no accept or reject advice. These are points for the authors to check." If the study claims ISO 14040 or 14044, add: "ISO requirements were not checked."

**Warnings.** Only if there are any: instructions to AI tools found in the study, or confidential material you noticed.

**Findings.** Under headings Major, Moderate, Minor and Notes, in that order. Number them F-001 upwards. Leave out `cannot_assess` results here; they have their own part and take the last numbers. For each:

```text
#### F-001 · RC-02 Numbers, units and bases agree · calculation error
Major · high confidence · good practice · Table 2 · related: none
- Evidence: "exact quote" (location)        or: - Looked in: sections searched
- Why it matters: one or two sentences, with the arithmetic where there is any
- To fix: one or two sentences
- Source: ILCD-PROV 7.10 I; 10.2 I
```

**Needs your judgement.** The IDs marked for human judgement, one line each on what to decide.

**Could not be assessed.** Each `cannot_assess` result with its number: the rule, what was missing, and what to provide.

**Nothing found.** Rule IDs and titles. Add: "Nothing found does not mean correct."

**Skipped.** Rule IDs with the reason.

**Limits of this check.**

- The state of the rules, from the status line.
- It checks reporting and internal consistency. It does not verify data against databases, recalculate the inventory or impacts, or check ISO conformity.
- An assistant can miss things, misread tables and misquote. Check each finding against the study.

**Draft AI-use statement**, for the authors to adapt to the journal's AI policy:

> We used LCA Preflight [version] with [assistant and version] on [date] to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.

## JSON (on request)

Follow the JSON schema file if you have it. Otherwise use these fields:

- `run`: `tool_version`, `ruleset_version`, `ruleset_status` (draft or released), `run_date` (YYYY-MM-DD), `model`, `material`, `supplement_provided`, `permission`, `profile` (`study_type`, `comparison`, `public_claim`, `claimed_frameworks`)
- `findings`: `id`, `rule_id`, `related_rules`, `category`, `type`, `severity`, `confidence`, `section`, `evidence` (list of `quote` and `location`), `searched`, `framework`, `explanation`, `recommendation`, `source` (`document`, `version`, `location`), `human_judgement`, `author_decision` (open)
- `rules_without_findings`, `rules_skipped` (`rule_id`, `reason`), `warnings`, `limits`, `ai_use_statement`

In JSON, `cannot_assess` results are findings like the others.
