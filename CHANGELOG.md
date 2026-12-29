# Changelog

Versions follow [semantic versioning](https://semver.org). A version is a **release** only when at least 15 rules have been checked by the maintainer. Until then it is a draft, and every report says so.

## Unreleased

- Source register: publication details, licences and current ISO editions added, and ISO 14071:2024 listed. An author's name in NOTICE.md corrected.
- GS-04 now quotes the obligation in ILCD 6.10 V rather than the permission; LI-07 also cites ILCD 7.4.3.6 II on inventorying land use. Both wait for the maintainer's re-check.
- New rule SB-04: offsets and outside carbon credits are kept out of the results (ILCD 6.6 VII).
- New rule LI-08: field emissions for farm and forest products (ILCD 7.4.4.1 I).
- New rule RC-05: a stated critical review can be traced (ILCD 10.3 IV).
- LI-05 no longer presents substitution as the only ILCD route: allocation is the fallback in Situations A, B and C1 and the method in C2. LI-04 covers every goal situation and the two allocation steps.
- GS-01, GS-02, GS-05, GS-06, SB-02, LI-07, IA-01, IA-02 and RC-04 corrected or extended, mostly to avoid false findings. RC-01 now defaults to major, in line with the severity definition. Changed and new rules are marked as not yet checked by the maintainer.

## 0.1.0 draft (29 December 2026)

First public draft. Not a release.

- 29 rules on goal and scope, system boundary, inventory, impact assessment, interpretation and reporting, checked by AI against their sources and by the maintainer.
- A skill for Claude, a prompt for other assistants and a checklist to apply by hand.
- `lca-preflight check-study` and `check-report`: local checks without AI.
- A registered self-run benchmark: see [`docs/validation_report.md`](docs/validation_report.md).
- The time limit of the hostile-input test is 30 s, up from 10 s: it failed on a busy two-core machine.
