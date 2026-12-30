"""One shape for everything the checks report."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, replace
from typing import Literal

from . import __version__
from .textio import printable

Kind = Literal["mismatch", "hint", "problem", "note"]
_LONG = 10_000  # characters; for text that is shown whole

# mismatch: arithmetic on the study's own numbers. hint: a word or pattern match in the study.
# problem: a report contradicts the study or the rules. note: something in a report to look at.
ORDER = {"problem": 0, "mismatch": 1, "note": 2, "hint": 3}


@dataclass(frozen=True)
class Item:
    """One line of output: what was seen, how certain it is (kind) and where."""

    check: str
    kind: Kind
    message: str
    line: int | None = None
    ref: str = ""  # a finding ID, a table label or similar
    rules: tuple[str, ...] = ()
    evidence: str = ""


def sort_items(items: list[Item]) -> list[Item]:
    """A stable order, so that two runs on the same files print the same text."""
    return sorted(
        set(items),
        key=lambda i: (ORDER[i.kind], i.line is None, i.line or 0, i.check, i.ref, i.message, i.evidence),
    )


def _safe(item: Item) -> Item:
    """The item without control or invisible characters in any field.

    Labels, headings and IDs come from the study or the report, which are untrusted.
    """
    return replace(
        item,
        message=printable(item.message, _LONG),
        ref=printable(item.ref, 200),
        rules=tuple(printable(rule, 40) for rule in item.rules),
        evidence=printable(item.evidence),
    )


def as_json(command: str, inputs: list[str], items: list[Item], notes: list[str]) -> str:
    """The result as JSON, without control or invisible characters."""
    payload = {
        "tool": "lca-preflight",
        "version": __version__,
        "command": command,
        "inputs": [printable(name, _LONG) for name in inputs],
        "notes": [printable(note, _LONG) for note in notes],
        "items": [{**asdict(i), "rules": list(i.rules)} for i in map(_safe, sort_items(items))],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def as_text(title: str, preface: str, items: list[Item], notes: list[str]) -> str:
    """The result as plain text for a terminal."""
    out = [f"LCA Preflight {__version__}: {printable(title, _LONG)}", preface, ""]
    ordered = [_safe(item) for item in sort_items(items)]
    for item in ordered:
        where = " · ".join(
            part for part in (f"line {item.line}" if item.line else "", item.ref, ", ".join(item.rules)) if part
        )
        out.append(f"{item.kind.upper():8} {item.check}" + (f"  [{where}]" if where else ""))
        out.append(f"         {printable(item.message, 600)}")
        if item.evidence:
            out.append(f"         > {item.evidence}")
    if not ordered:
        out.append("Nothing to show. This does not mean the content is correct.")
    else:
        counts = {kind: sum(i.kind == kind for i in ordered) for kind in ORDER}
        summary = ", ".join(
            f"{n} {kind}{'es' if kind == 'mismatch' and n > 1 else 's' if n > 1 else ''}"
            for kind, n in counts.items()
            if n
        )
        out += ["", summary + "."]
    out += [""] + [f"Note: {printable(note, 600)}" for note in notes]
    return "\n".join(out).rstrip() + "\n"
