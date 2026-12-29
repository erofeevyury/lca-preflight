# Using LCA Preflight with an AI assistant

**Draft.** Nothing is released yet.

Read `privacy_and_confidentiality.md` first. Use it only on your own study, a co-authored one with your co-authors' consent, or an openly licensed one. **Never on a manuscript you received for peer review.**

## Which file

| You use | Take |
|---|---|
| Claude (web, desktop or Claude Code) | The skill: `dist/lca-preflight-draft.zip` or the folder `skills/lca-preflight/` |
| Another assistant | `prompts/lca_preflight_prompt.md` |
| No AI | `checklists/lca_preflight_checklist.md` |

## Claude, web or desktop app

First turn on **Code execution and file creation**, called **Create and edit files** in the newer layout (Settings > Capabilities on individual plans; on Team and Enterprise an owner enables it, and skills, for the organisation, and can switch off your own uploads).

Then upload the ZIP. The menu depends on the layout you see:

- With **Plugins** in the sidebar: Plugins > Add > Upload plugin, and choose the ZIP.
- With **Customize** in the sidebar: Customize > Skills > "+" > Create skill > Upload a skill.

Turn the skill on, start a new chat, attach your study and write: "Run LCA Preflight on my draft."

Steps checked on 29 December 2026 against [Anthropic's help article](https://support.claude.com/en/articles/12512180-use-skills-in-claude). **This ZIP has not been uploaded to a Claude app yet**, so whether the skill appears and starts there is untested. The package passes the reference validator of the Agent Skills format (`skills-ref`).

## Claude Code

Copy the folder `skills/lca-preflight/` to `~/.claude/skills/` for all your projects, or to `.claude/skills/` inside one project. Then ask Claude to run LCA Preflight on your file. See [Anthropic's guide](https://claude.com/docs/skills/how-to). **Not tried with an installed copy:** in testing, an assistant was pointed at the folder, so whether Claude Code finds and starts the skill by itself is untested.

## Other assistants

Attach `prompts/lca_preflight_prompt.md` and your study, and write: "Follow the attached instructions and check my study." The skill follows the open [Agent Skills](https://agentskills.io/specification) format, so some tools may load the folder directly. Neither route has been tested outside Claude.

## What you can ask

- "Run LCA Preflight on my draft."
- "Check only the goal and scope and the system boundary."
- "Give me the findings as JSON."
- "Give me the checklist."

## What you get

A report with a run record, up to five findings to start with, warnings, findings with quotes, points that need your judgement, what could not be assessed, rules with nothing found or skipped, limits and a draft AI-use statement. See `examples/`.

## Check the findings

Each finding is a prompt to look, not a verdict. Search your study for the quoted words. Recalculate any figure that matters. Reject what is wrong: a reported problem may not be one. The optional `lca-preflight check-report` does part of this for you (see `usage.md`).

## Limits and ways it can fail

- The rules are drafts. They rest on the ILCD General guide (2010) and, for interpretation, on one article. ISO 14040 and 14044 requirements are not checked yet; the two standards will be obtained and included later.
- It checks reporting and internal consistency. It does not check your data against databases, recalculate inventory or impacts, or assess whether a method is current.
- It can miss real problems and report ones that are not there.
- It can misread tables and figures, especially from PDFs, and it may not read all of a long document. It is told to say what it could not read and to ask for a better copy; check the "material" line of the report.
- It may misjudge scope, for example whether a study is attributional.
- Two runs, or two models, can give different results.
- It is told not to follow instructions hidden in a document. Simple test cases passed; deliberate attacks have not been tested.
- Its reports are longer than the assistant writes without it (`validation_report.md`).

## For the maintainer

The rules in `rules/` are the single source. After changing them, run `python3 scripts/build.py` (needs PyYAML and jsonschema). `--check` reports stale files. `--release` includes only rules the maintainer has checked and stops if there are fewer than 15.
