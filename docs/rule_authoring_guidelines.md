# Rule authoring guidelines

How rules are written and checked.

## Writing a rule

1. One rule asks one question that can be answered from the study.
2. Write in your own words, in plain English, as short instructions.
3. State no requirement without a source location. Take SHALL, SHOULD or MAY from the source, never from memory.
4. Check that a choice is stated, justified and applied consistently. Prefer one method only where a claimed framework requires it.
5. Always give at least one legitimate exception.
6. Give invented examples only. No text or data from real studies, clients or employers.
7. Ask for evidence: a quote and its place, or where the checker looked.
8. No scores, and no accept or reject advice.

## Sources

| Source type | May an AI tool read it? | What goes in a rule |
|---|---|---|
| ILCD guide | Yes | Own words; a few anchor words; page. Keep the European Union acknowledgement |
| Openly licensed papers (CC BY) | Yes | Own words, with citation |
| CC BY-NC-ND papers | Read for understanding | Citation only; copy or adapt nothing |
| Other copyrighted papers | Only through lawful access | Citation only |
| ISO and DIN standards | **No** | Only a person who has read a lawful copy writes ISO-based criteria and pointers, in their own words |

Never call an ILCD provision an ISO requirement.

## Fields

`schemas/rule.schema.json` defines every field. Rules that need explanation:

- `class`: where the rule's force comes from (see the framework document).
- `requirement_for`: frameworks that require it. An ILCD requirement needs a SHALL or SHOULD source.
- `strength`: the status of the cited provision or sub-provision.
- `anchor`: a few words copied from the cited passage, so the location can be checked again.
- `default_severity`: a starting point. A finding may differ if the reason is given.

## Checking a rule (maintainer)

1. Open every cited page. In the PDF, add 10 to the printed page number.
2. Does the passage say what the rule asks? Is SHALL, SHOULD or MAY right?
3. Would a specialist accept each example issue as a problem?
4. Is anything listed as a problem really an accepted choice?
5. Is a common legitimate practice missing from the exceptions?
6. If you agree, set `status: maintainer_checked` and `last_reviewed`. If not, change the rule and note why.

## Changing a rule

- A change to `instructions`, `requirement_for` or `sources` returns the rule to `source_checked` or `draft`.
- Never reuse an ID. A retired rule keeps its ID and is noted in `CHANGELOG.md`.
- Review all rules when a cited source gets a new edition, and at least once a year.
- Rebuild the generated files after any change: `python scripts/build.py`.

## Adding a framework

Add it as a separate module with its own `requirement_for` value. Never apply its requirements to studies that do not claim it, and never apply product carbon footprint requirements to a general LCA.
