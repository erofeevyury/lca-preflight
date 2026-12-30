"""The rule facts that ``scripts/build.py`` writes into the package."""

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import cache
from importlib import resources
from typing import Any


@dataclass(frozen=True)
class Rule:
    """What the checker needs to know about one rule."""

    id: str
    title: str
    category: str
    default_severity: str
    human_judgement: str
    sources: frozenset[tuple[str, str]]


@dataclass(frozen=True)
class Ruleset:
    """The rules shipped with the package, and whether they are still a draft."""

    version: str
    status: str  # "draft" or "released"
    status_line: str
    rules: dict[str, Rule]


def data_text(name: str) -> str:
    # "/" one part at a time: joinpath() takes a single argument in Python 3.10's type stubs.
    return (resources.files("lca_preflight") / "data" / name).read_text(encoding="utf-8")


def schema() -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads(data_text("review_output.schema.json"))
    return loaded


@cache
def load() -> Ruleset:
    """The packaged ruleset, read once."""
    data = json.loads(data_text("rules.json"))
    rules = {
        r["id"]: Rule(
            id=r["id"],
            title=r["title"],
            category=r["category"],
            default_severity=r["default_severity"],
            human_judgement=r["human_judgement"],
            sources=frozenset((s["document"], s["location"]) for s in r["sources"]),
        )
        for r in data["rules"]
    }
    return Ruleset(data["ruleset_version"], data["ruleset_status"], data["status_line"], rules)
