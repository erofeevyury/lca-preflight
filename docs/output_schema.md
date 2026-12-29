# Output format

The skill writes a readable Markdown report by default and JSON on request. The formal definition is `schemas/review_output.schema.json`; this page explains it.

## Run record

| Field | Content |
|---|---|
| tool_version, ruleset_version | Release numbers |
| ruleset_status | draft or released |
| run_date | Date of the run |
| model | As the assistant reports it; the author confirms |
| material, supplement_provided | What was given to the tool |
| permission | Own study, co-authored with consent, or openly licensed |
| profile | Study type, comparison, public claim, claimed frameworks |

## Finding

| Field | Content |
|---|---|
| id | `F-001`, unique in a report |
| rule_id | For example `GS-02` |
| related_rules | Other rules the same problem touches, so it is reported once |
| category | goal_and_scope, system_boundary, inventory, impact_assessment, interpretation, reporting |
| type | One of the eight types in `review_workflow.md` |
| severity | major, moderate, minor, note |
| confidence | high, medium, low |
| section | Where in the study |
| evidence, searched | Quotes with location, or where it looked |
| framework | Which framework applies, or good practice |
| explanation | Why it matters |
| recommendation | What to clarify or correct |
| source | Document, version, location |
| human_judgement | true or false |
| author_decision | open, accepted, rejected, unsure |

## Around the findings

| Field | Content |
|---|---|
| rules_without_findings | Rules checked with nothing found |
| rules_skipped | Rules that did not apply or were not asked for, with the reason |
| warnings | For example instructions to AI tools found in the study |
| limits | What this run could not do |
| ai_use_statement | Draft for the authors |

Every rule ends up in a finding, in rules_without_findings or in rules_skipped.

## Example

An invented study, cut down to two findings and one skipped rule, so it does not account for all rules. It claims ISO 14044, yet the findings say good practice, because no ISO-based requirement has been checked yet. A full example is in `examples/`.

```json
{
  "run": {
    "tool_version": "0.1.0",
    "ruleset_version": "0.1.0",
    "ruleset_status": "draft",
    "run_date": "2026-12-29",
    "model": "assistant name and version",
    "material": ["main text"],
    "supplement_provided": false,
    "permission": "own study",
    "profile": {
      "study_type": "attributional product LCA",
      "comparison": false,
      "public_claim": false,
      "claimed_frameworks": ["ISO 14044"]
    }
  },
  "findings": [
    {
      "id": "F-001",
      "rule_id": "GS-02",
      "related_rules": [],
      "category": "goal_and_scope",
      "type": "potential_inconsistency",
      "severity": "major",
      "confidence": "high",
      "section": "Methods 2.1; Results 3",
      "evidence": [
        {"quote": "The functional unit is 1 kg of dried product.", "location": "Methods 2.1"},
        {"quote": "Table 3 shows impacts per 1,000 packs.", "location": "Results 3"}
      ],
      "searched": [],
      "framework": "good practice",
      "explanation": "Results use another basis than the stated functional unit, with no conversion.",
      "recommendation": "Report Table 3 per functional unit, or give the conversion.",
      "source": {"document": "ILCD-PROV", "version": "1st edition, March 2010", "location": "6.4 III, IV, IX"},
      "human_judgement": false,
      "author_decision": "open"
    },
    {
      "id": "F-002",
      "rule_id": "LI-04",
      "related_rules": [],
      "category": "inventory",
      "type": "cannot_assess",
      "severity": "note",
      "confidence": "high",
      "section": "Methods 2.3",
      "evidence": [
        {"quote": "Allocation factors are given in the supplement.", "location": "Methods 2.3"}
      ],
      "searched": ["main text"],
      "framework": "good practice",
      "explanation": "The supplement was not provided, so the allocation factors could not be checked.",
      "recommendation": "Provide the supplement and run the check again.",
      "source": {"document": "ILCD-PROV", "version": "1st edition, March 2010", "location": "6.5.4 I; 7.9.3 III, VII, VIII"},
      "human_judgement": false,
      "author_decision": "open"
    }
  ],
  "rules_without_findings": [],
  "rules_skipped": [
    {"rule_id": "IN-03", "reason": "no comparison in the study"}
  ],
  "warnings": [],
  "limits": ["The supplement was not provided."],
  "ai_use_statement": "We used LCA Preflight [version] with [assistant and version] on [date]. The authors reviewed each finding."
}
```

## Report outline

1. Run record and study profile
2. Start here: up to five major findings, one line each
3. Warnings, if any
4. Findings: major, moderate, minor, notes
5. Needs your judgement
6. Could not be assessed
7. Rules with nothing found, and rules skipped
8. Limits of this check
9. Draft AI-use statement

The layout the skill follows is in `skills/lca-preflight/references/report_format.md`.

## Draft AI-use statement

> We used LCA Preflight [version] with [assistant and version] on [date] to check the completeness and consistency of our reporting. The authors reviewed each finding and take full responsibility for the manuscript.

Authors adapt it to the target journal's policy (see [privacy and confidentiality](privacy_and_confidentiality.md)).
