from pathlib import Path

import pytest

from lca_preflight import document, report, report_checks, rules, study

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "01_reusable_cup"


@pytest.fixture(scope="session")
def example_study() -> str:
    return (EXAMPLE / "study.md").read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def example_report_md() -> str:
    return (EXAMPLE / "report.md").read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def example_report_json() -> str:
    return (EXAMPLE / "report.json").read_text(encoding="utf-8")


def study_items(text: str):
    items, _ = study.check_study(document.parse(text))
    return items


def checks_of(items) -> set[str]:
    return {i.check for i in items}


def report_items(report_text: str, study_text: str, name: str = "report.md"):
    parsed = report.parse(name, report_text)
    items, _ = report_checks.check_report(parsed, [study_text], rules.load())
    return items
