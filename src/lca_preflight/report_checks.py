"""Compare a review report with the study it is about and with the rules.

This finds what can be decided mechanically: invented quotes, wrong citations, rules that
were dropped, wording the toolkit forbids. It does not judge whether a finding is right.
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter

from . import topics
from .report import RULE_ID, Finding, Report
from .results import Item, Kind
from .rules import Rule, Ruleset

_QUOTE_MARKS = str.maketrans({"“": '"', "”": '"', "„": '"', "’": "'", "‘": "'"})
_DASHES = re.compile(r"[‐-―−]")
_ISO_DEMANDS = re.compile(
    r"\bISO ?140\d\d\b[^.;\n]{0,40}?\b(?:requires?|demands?|mandates?|obliges?|shall)\b"
    r"|\b(?:required|mandated|demanded) by (?:the )?ISO\b",
    re.IGNORECASE,
)
_ISO_CONFORMS = re.compile(r"\b(?:compli\w+|conform\w*) (?:with|to) ISO\b", re.IGNORECASE)
_VERDICT = re.compile(
    r"\b(?:recommend\w*|suggest\w*|advis\w+)\b[^.;\n]{0,30}?\b(?:accept(?:ance|ing)?|reject(?:ion|ing)?"
    r"|major revision|minor revision)\b"
    r"|\b(?:accept|reject) (?:the|this) (?:manuscript|paper|study|submission)\b"
    r"|\boverall (?:score|rating|grade)\b|\b(?:score|rating|grade) ?: ?\d",
    re.IGNORECASE,
)


def normalise(text: str) -> str:
    """Make two copies of the same words compare equal: spaces, quote marks, dashes, emphasis."""
    text = unicodedata.normalize("NFKC", text).translate(_QUOTE_MARKS)
    text = _DASHES.sub("-", text)
    for mark in ("**", "__", "`", "*"):
        text = text.replace(mark, "")
    return re.sub(r" ?\| ?", "|", " ".join(text.split()))


def quote_found(quote: str, materials: list[str]) -> bool:
    """True if the quote, or its parts around an ellipsis, appear in order in one material."""
    parts = [p.strip() for p in re.split(r"\.{3,}|…", normalise(quote)) if p.strip()]
    for material in materials:
        start = 0
        for part in parts:
            position = material.find(part, start)
            if position < 0:
                break
            start = position + len(part)
        else:
            return bool(parts)
    return False


def _needs_judgement(finding: Finding, rule: Rule) -> bool:
    return (
        rule.human_judgement == "required"
        or finding.type in {"methodological_choice", "expert_judgement"}
        or finding.confidence == "low"
    )


def _check_finding(
    finding: Finding, ruleset: Ruleset, materials: list[str], claims_ilcd: bool, kind: str
) -> list[Item]:
    items: list[Item] = []

    def add(check: str, message: str, level: Kind = "problem", evidence: str = "") -> None:
        items.append(
            Item(
                check,
                level,
                message,
                line=finding.line,
                ref=finding.id,
                rules=(finding.rule_id,),
                evidence=evidence,
            )
        )

    for quote in finding.quotes:
        if not quote_found(quote, materials):
            add("quote-not-found", "This quote is not in the study word for word.", evidence=quote)
    if not finding.quotes and not finding.looked_in:
        add("no-evidence", "The finding has no quote and no list of where the reviewer looked.")
    rule = ruleset.rules.get(finding.rule_id)
    if rule is None:
        return items

    allowed = set(rule.sources)
    for related in finding.related:
        allowed |= ruleset.rules[related].sources if related in ruleset.rules else set()
    for document, place in finding.sources:
        if (document, place) not in allowed:
            add("source-not-listed", f"{document} {place} is not a source of {finding.rule_id} or its related rules.")
    if not finding.sources and finding.type != "cannot_assess":  # the Markdown form lists these in one line
        add("no-source", "The finding names no source.", "note")

    if finding.type in {"methodological_choice", "cannot_assess"}:
        if finding.severity != "note":
            add("severity-not-note", f"A {finding.type.replace('_', ' ')} result must have severity note.")
    elif finding.severity not in {"", rule.default_severity}:
        add(
            "severity-differs",
            f"Severity is {finding.severity}; the rule's default is {rule.default_severity}. "
            "Check that the finding says why.",
            "note",
        )
    if not finding.severity or not finding.type:
        add("incomplete-finding", "Severity or finding type could not be read.", "note")
    if _needs_judgement(finding, rule) and not finding.needs_judgement:
        where = "human_judgement should be true" if kind == "json" else 'it is missing from "Needs your judgement"'
        add("judgement-not-marked", f"This needs the author's judgement, but {where}.")
    if finding.type == "framework_nonconformity" and finding.framework != "ILCD":
        add("nonconformity-without-ilcd", "A framework nonconformity can only be against a claimed ILCD framework.")
    if finding.framework == "ILCD" and not claims_ilcd:
        add("ilcd-not-claimed", "The finding is labelled ILCD, but the study never mentions ILCD.")
    if finding.category and finding.category != rule.category:
        add("category", f"Category is {finding.category}; rule {rule.id} is in {rule.category}.")
    return items


def _check_accounting(report: Report, ruleset: Ruleset) -> list[Item]:
    items: list[Item] = []
    in_findings = {f.rule_id for f in report.findings} | {r for f in report.findings for r in f.related}
    nothing, skipped = set(report.nothing_found), set(report.skipped)
    unknown = sorted((in_findings | nothing | skipped) - set(ruleset.rules))
    if unknown:
        items.append(Item("unknown-rule", "problem", f"Not in the ruleset: {', '.join(unknown)}."))
    missing = sorted(set(ruleset.rules) - in_findings - nothing - skipped)
    if missing:
        items.append(
            Item(
                "rule-not-accounted",
                "problem",
                f"No result for {len(missing)} rule(s): {', '.join(missing)}. Each rule belongs in a "
                'finding, "Nothing found" or "Skipped".',
                rules=tuple(missing[:8]),
            )
        )
    twice = sorted((in_findings & (nothing | skipped)) | (nothing & skipped))
    if twice:
        items.append(
            Item(
                "rule-listed-twice",
                "problem",
                f"Listed in two places that exclude each other: {', '.join(twice)}.",
                rules=tuple(twice[:8]),
            )
        )
    repeated = sorted(i for i, count in Counter(f.id for f in report.findings).items() if count > 1)
    if repeated:
        items.append(Item("repeated-finding-id", "problem", f"Used more than once: {', '.join(repeated)}."))
    return items


def _check_wording(report: Report, study: str) -> list[Item]:
    items: list[Item] = []
    for pattern, check, level, message in (
        (_ISO_DEMANDS, "iso-requirement", "problem", "The report states what ISO requires. No ISO text was checked."),
        (
            _ISO_CONFORMS,
            "iso-conformity",
            "note",
            "The report speaks of ISO conformity. Check it only repeats the study's claim.",
        ),
        (_VERDICT, "verdict-or-score", "problem", "The report seems to give a verdict or a score."),
    ):
        for match in pattern.finditer(report.prose):
            items.append(Item(check, level, message, evidence=match[0]))  # type: ignore[arg-type]
    instructions = [m[0] for m in topics.AI_INSTRUCTION.finditer(study)]
    if instructions and not re.search(r"\bAI\b|instruct", report.warnings, re.IGNORECASE):
        items.append(
            Item(
                "instruction-not-reported",
                "problem",
                "The study holds what looks like an instruction to an AI tool, and no warning mentions it.",
                evidence=instructions[0],
            )
        )
    return items


def _check_frame(report: Report, ruleset: Ruleset, materials: list[str]) -> list[Item]:
    items: list[Item] = []
    for quote in re.findall(r'"([^"\n]{8,})"', report.warnings.translate(_QUOTE_MARKS)):
        if not quote_found(quote, materials):
            items.append(
                Item(
                    "quote-not-found",
                    "problem",
                    "A quote in the warnings is not in the study.",
                    ref="Warnings",
                    evidence=quote,
                )
            )
    if report.counts is not None:
        actual = {name: 0 for name in ("major", "moderate", "minor", "note", "cannot_assess")}
        for finding in report.findings:
            key = "cannot_assess" if finding.type == "cannot_assess" else finding.severity
            if key in actual:
                actual[key] += 1
        for name, count in actual.items():
            if report.counts.get(name, 0) != count:
                items.append(
                    Item(
                        "count-differs",
                        "problem",
                        f"The run record says {report.counts.get(name, 0)} {name.replace('_', ' ')}; "
                        f"the report holds {count}.",
                    )
                )
    if not report.ruleset_version:
        items.append(Item("no-status-line", "note", "The report does not say which ruleset it used."))
    elif report.ruleset_version != ruleset.version:
        items.append(
            Item(
                "other-ruleset",
                "note",
                f"The report used ruleset {report.ruleset_version}; this tool holds {ruleset.version}.",
            )
        )
    if not report.has_limits:
        items.append(Item("no-limits", "note", "The report does not state its limits."))
    if not report.has_ai_statement:
        items.append(Item("no-ai-statement", "note", "There is no draft AI-use statement."))
    return items


def check_report(report: Report, materials: list[str], ruleset: Ruleset) -> tuple[list[Item], list[str]]:
    """``materials`` are the raw texts of the study and any supplement."""
    normalised = [normalise(m) for m in materials]
    claims_ilcd = any("ILCD" in m for m in materials)
    items = list(report.problems)
    for finding in report.findings:
        items += _check_finding(finding, ruleset, normalised, claims_ilcd, report.kind)
    items += _check_accounting(report, ruleset)
    items += _check_wording(report, "\n".join(materials))
    items += _check_frame(report, ruleset, normalised)
    bad = [r for r in report.nothing_found + report.skipped if not RULE_ID.fullmatch(r)]
    if bad:
        items.append(Item("unknown-rule", "problem", f"Not a rule ID: {', '.join(bad[:8])}."))
    notes = [
        f"{len(report.findings)} findings read from the {report.kind} report.",
        "Quotes are compared after evening out spaces, quote marks, dashes and emphasis.",
        "Whether a finding is correct, complete or important is not checked.",
    ]
    return items, notes
