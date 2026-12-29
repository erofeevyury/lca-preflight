# Contributing

This is a draft maintained by one person in spare time. Contributions are welcome and none is needed for it to work. Replies may be slow.

## Most useful

- A rule that is wrong, too strict, or misses a legitimate practice. Say which rule and why, and give the source.
- An openly licensed source that would support or correct a rule.
- A bug in the automated checks, with a small invented input that shows it.

## Please do not post

- A manuscript you received for peer review, or any part of it.
- Unpublished work that is not yours to share, client or employer data, or personal data.
- Text from ISO, DIN, CEN or other copyrighted standards. Give the clause number at most.
- Text copied from a paper unless its licence allows it.

## Changing rules

Read [rule authoring guidelines](docs/rule_authoring_guidelines.md). Edit the YAML in `rules/`, then rebuild:

```bash
pip install -e '.[dev]'
python scripts/build.py
pytest
ruff check . && ruff format --check .
mypy
```

A changed rule goes back to unchecked until the maintainer has read its source.

## Licence of contributions

By contributing you agree that code is licensed under MIT and everything else under CC BY 4.0.
