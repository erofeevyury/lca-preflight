# Installation

The skill and the prompt need no installation beyond what `docs/usage.md` describes. This page is for the automated checks, which run on your own computer.

## You need

- Python 3.10 or newer
- One Python package, `jsonschema` 3.2 or newer (pip installs it for you)
- [pandoc](https://pandoc.org), only if your study is in Word or LaTeX

## Install

The package is not on PyPI. Install it from a copy of this repository:

```bash
git clone https://github.com/erofeevyury/lca-preflight.git
cd lca-preflight
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install .
lca-preflight --version
```

To run it without installing, if `jsonschema` is already present:

```bash
PYTHONPATH=src python3 -m lca_preflight --version
```

## For development

```bash
pip install -e '.[dev]'
pytest                                  # tests
pytest --cov=lca_preflight --cov-branch # coverage
ruff check . && ruff format --check .   # lint and format
mypy                                    # types
bandit -r src scripts                   # security scan
pip-audit                               # known vulnerabilities in dependencies
python -m build                         # wheel and source archive in dist/
python scripts/build.py --check         # generated files match the rules
```

`python -m build` writes to `dist/`, which also holds the skill ZIP.

Versions used for the last full check (29 December 2026, Linux, Python 3.13): jsonschema 4.26.0, pytest 9.2.0, pytest-cov 7.1.0, ruff 0.17.8, mypy 2.5.0, bandit 1.9.4, pip-audit 2.10.1, build 1.6.1. `pyproject.toml` gives minimum versions; they are not locked. The same checks also pass on Python 3.10.

## Remove

Delete the `.venv` folder. Nothing is written elsewhere.
