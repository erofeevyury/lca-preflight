# Changelog

Versions follow [semantic versioning](https://semver.org). A version is a **release** only when at least 15 rules have been checked by the maintainer. Until then it is a draft, and every report says so.

## 0.1.0 draft (29 December 2026)

First public draft. Not a release.

- 29 rules on goal and scope, system boundary, inventory, impact assessment, interpretation and reporting, checked by AI against their sources and by no person.
- A skill for Claude, a prompt for other assistants and a checklist to apply by hand.
- `lca-preflight check-study` and `check-report`: local checks without AI.
- A registered self-run benchmark. The skill found no more seeded errors than the same assistant without it. See [`docs/validation_report.md`](docs/validation_report.md).
