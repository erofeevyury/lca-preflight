"""Read a review report, in the Markdown or the JSON form, into one shape."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, replace
from typing import Any

from jsonschema import Draft7Validator

from . import rules
from .errors import InputError
from .results import Item

SEVERITIES = ("major", "moderate", "minor", "note")
TYPES = (
    "calculation_error",
    "framework_nonconformity",
    "potential_inconsistency",
    "missing_information",
    "insufficient_transparency",
    "methodological_choice",
    "expert_judgement",
    "cannot_assess",
)
RULE_ID = re.compile(r"\b[A-Z]{2}-\d{2}\b")
# The category names a report may put before its rule IDs, as in "- Inventory: LI-04, LI-06"
CATEGORY_NAMES = ("goal and scope", "system boundary", "inventory", "impact assessment", "interpretation", "reporting")
_FINDING_HEADING = re.compile(r"#{3,5} *\**(F-\d{3})\b(.*)")
_FINDING_REF = re.compile(r"\bF-\d{3}\b")
_BOLD_AI_STATEMENT = re.compile(r"\s*\*\*(draft )?ai[- ]use", re.I)
_UNASSESSED = re.compile(r"(F-\d{3})\** *[·:—–-] *\**([A-Z]{2}-\d{2})\b")
_UNASSESSED_LINE = re.compile(r" *\*\*(F-\d{3})\** *[·:—–-] *\**([A-Z]{2}-\d{2})\b")
_UNASSESSED_ROW = re.compile(r" *\| *\**(F-\d{3})\** *\| *\**([A-Z]{2}-\d{2})\b")
_BULLET = re.compile(r" {0,3}[-*+] +")
_ASIDE = re.compile(r" *\([^()]*\)")
_SEVERITY = re.compile(r"\**(major|moderate|minor|note)\b", re.IGNORECASE)
_CONFIDENCE = re.compile(r"(high|medium|low) confidence\b")
_OTHER_QUOTE = re.compile(r"“([^“”]{1,1500})”|`([^`]{1,1500})`")
# What may stand before an opening, and after a closing, straight quote mark.
_OPENS_AFTER = frozenset(" \t([{-—–/|*_:=>'‘“")
_CLOSES_BEFORE = frozenset(" \t.,;:!?)]}<>[(-—–/|*_'’”…")
_DOCUMENT = re.compile(r"(ILCD-PROV|LAURENT-2020)[ ,]*(.*)")
# Bounded repeats: a long run of dotted numbers must not stall the reader.
_ILCD_PLACE = re.compile(r"\b(\d{1,3}(?:\.\d{1,3}){1,6}) +([IVXL]+(?:(?: *, *| +and +)[IVXL]+)*)")


@dataclass(frozen=True)
class Finding:
    """One finding, as read from a review report."""

    id: str
    rule_id: str
    related: tuple[str, ...] = ()
    type: str = ""
    severity: str = ""
    confidence: str = ""
    framework: str = ""
    category: str = ""
    quotes: tuple[str, ...] = ()
    looked_in: bool = False
    sources: tuple[tuple[str, str], ...] = ()
    needs_judgement: bool = False
    line: int | None = None


@dataclass
class Report:
    """A review report, from Markdown or JSON, with the faults met while reading it."""

    kind: str  # "markdown" or "json"
    findings: list[Finding] = field(default_factory=list)
    nothing_found: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    warnings: str = ""
    prose: str = ""  # the report's own words, without quoted study text
    ruleset_version: str = ""
    counts: dict[str, int] | None = None
    has_limits: bool = False
    has_ai_statement: bool = False
    problems: list[Item] = field(default_factory=list)


def parse_sources(text: str) -> tuple[tuple[str, str], ...]:
    """("ILCD-PROV", "6.4 III") pairs from text such as "ILCD-PROV 6.4 III, IV; 10.2 I"."""
    found: list[tuple[str, str]] = []
    document = ""
    # Asides go first: one may hold a semicolon.
    for part in re.sub(r"\([^()]*\)", "", text).split(";"):
        part = part.replace("`", "").replace("*", "").strip(" .")
        named = _DOCUMENT.match(part)
        if named:
            document, part = named[1], named[2].strip(" .:")
        if not part or part.lower().startswith(("none", "rule ")):
            continue
        if document != "LAURENT-2020":
            places = _ILCD_PLACE.findall(part)
            for section, items in places:
                found += [(document or "ILCD-PROV", f"{section} {item}") for item in re.split(r" *, *| +and +", items)]
            if places:
                continue
        found.append((document or "unnamed", part))
    return tuple(found)


def _bullets(lines: list[str], nest: bool = False) -> list[str]:
    """Bullet texts, with their wrapped lines joined. ``nest`` keeps sub-bullets with their parent."""
    bullets: list[list[str]] = []
    open_bullet = False
    top = 0
    for line in lines:
        if _BULLET.match(line):
            indent = len(line) - len(line.lstrip())
            text = _BULLET.sub("", line, count=1).strip()
            if nest and bullets and indent > top:
                separator = "; " if bullets[-1][0].lstrip("*").lower().startswith("source") else ""
                bullets[-1].append(separator + text)
            else:
                bullets.append([text])
                top = indent
            open_bullet = True
        elif open_bullet and line.strip() and not line.startswith("#"):
            bullets[-1].append(line.strip())
        else:
            open_bullet = False
    return [" ".join(parts) for parts in bullets]


def quoted(text: str) -> tuple[str, ...]:
    """The quoted passages in ``text``, in order: straight, curly or code quotes.

    Straight quote marks are paired by the characters around them, so that two
    quotes in a row stay two and a quoted word inside a quote stays inside it.
    """
    spans: list[tuple[int, int, str]] = []
    depth = start = 0
    for index, char in enumerate(text):
        if char != '"':
            continue
        before = text[index - 1] if index else " "
        after = text[index + 1] if index + 1 < len(text) else " "
        if depth and not before.isspace() and after in _CLOSES_BEFORE:
            depth -= 1
            if not depth:
                spans.append((start, index + 1, text[start + 1 : index]))
        elif before in _OPENS_AFTER and not after.isspace():
            if not depth:
                start = index
            depth += 1
    if depth and text.rfind('"') > start:  # an unpaired mark inside: take up to the last one
        end = text.rfind('"')
        spans.append((start, end + 1, text[start + 1 : end]))
    spans += [(m.start(), m.end(), m[1] or m[2]) for m in _OTHER_QUOTE.finditer(text)]
    found: list[str] = []
    last = 0
    for begin, end, inner in sorted(spans):
        if begin >= last and 0 < len(inner) <= 1500:
            found.append(inner)
            last = end
    return tuple(found)


def _type_from(text: str) -> str:
    name = _ASIDE.sub("", text).strip(" *_").lower().replace(" ", "_").replace("-", "_")
    return name if name in TYPES else ""


def _with_meta_line(result: Finding, lines: list[str]) -> Finding:
    """Read severity, confidence, framework and related rules from the line under the heading.

    A report may put a title line first, and may explain a value in brackets or
    after the severity word.
    """
    for line in lines:
        if _BULLET.match(line):
            break
        parts = [p.strip(" *_") for p in _ASIDE.sub("", line).split("·")]
        severity = _SEVERITY.match(parts[0])
        if not severity or (len(parts) == 1 and parts[0].lower() not in SEVERITIES):
            continue
        result = replace(result, severity=severity[1].lower())
        for part in parts[1:]:
            low = part.lower()
            confidence = _CONFIDENCE.match(low)
            if confidence:
                result = replace(result, confidence=confidence[1])
            elif low in {"good practice", "ilcd"}:
                result = replace(result, framework="ILCD" if low == "ilcd" else low)
            elif low.startswith("related"):
                result = replace(result, related=result.related + tuple(RULE_ID.findall(part)))
        break
    return result


def _finding(number: int, heading: re.Match[str], lines: list[str]) -> Finding | None:
    rule = RULE_ID.search(heading[2])
    if not rule:
        return None
    last = heading[2].split("·")[-1]
    result = Finding(id=heading[1], rule_id=rule[0], type=_type_from(last), line=number)
    aside = re.search(r"\(related:([^()]*)\)", heading[2])
    if aside:
        result = replace(result, related=tuple(RULE_ID.findall(aside[1])))
    result = _with_meta_line(result, lines[1:])
    if result.type == "cannot_assess":  # its own list gives no severity and asks for no quote
        result = replace(result, severity=result.severity or "note", looked_in=True)
    for bullet in _bullets(lines[1:], nest=True):
        label, colon, rest = bullet.replace("**", "").partition(":")
        label = label.strip().lower()
        if not colon:
            continue
        if label.startswith("evidence"):
            result = replace(result, quotes=result.quotes + quoted(rest.strip()))
        elif label.startswith("looked in"):
            result = replace(result, looked_in=bool(rest.strip()))
        elif label.startswith("source"):
            result = replace(result, sources=parse_sources(rest))
    return result


def _sections(lines: list[str]) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in lines:
        if line.startswith("## "):
            current = sections.setdefault(line[3:].strip(" *").lower(), [])
        elif current is not None:
            current.append(line)
    return sections


def _listed_rules(lines: list[str]) -> list[str]:
    found: list[str] = []
    for line in lines:
        if line.lstrip(" -*+_").lower().startswith("none"):  # "None. RC-01 was applied because …"
            continue
        if _BULLET.match(line):
            label, _, rest = line.partition(":")
            ids = RULE_ID.findall(label)
            if not ids and label.lstrip(" -*+_").lower().startswith(CATEGORY_NAMES):
                ids = RULE_ID.findall(rest)
            found += ids
        elif "does not mean" not in line:
            found += RULE_ID.findall(line)
    return found


def _stated_counts(row: str) -> dict[str, int]:
    """The numbers in the run record, written "3 major" or "Major 3"."""
    low = row.lower()
    # At most six digits: int() refuses numbers of thousands of digits.
    counts = {name: int(n) for n, name in re.findall(r"(\d{1,6}) (major|moderate|minor|note)", low)}
    counts |= {name: int(n) for name, n in re.findall(r"\b(major|moderate|minor|note)s?\b:? (\d{1,6})", low)}
    unassessed = re.search(r"could not be assessed:? (\d{1,6})", low) or re.search(
        r"(\d{1,6})[^|;,.·\d]{0,40}?could not be assessed", low
    )
    counts["cannot_assess"] = int(unassessed[1]) if unassessed else 0
    return counts


def parse_markdown(text: str) -> Report:
    """Read a report written in the skill's Markdown layout."""
    lines = text.split("\n")
    report = Report("markdown")
    index = 0
    while index < len(lines):
        heading = _FINDING_HEADING.match(lines[index])
        if not heading:
            index += 1
            continue
        end = index + 1
        while end < len(lines) and not lines[end].startswith("#"):
            end += 1
        finding = _finding(index + 1, heading, lines[index:end])
        if finding:
            report.findings.append(finding)
        else:
            report.problems.append(
                Item(
                    "finding-without-rule",
                    "problem",
                    "A finding names no rule ID.",
                    line=index + 1,
                    evidence=lines[index],
                )
            )
        index = end

    sections = _sections(lines)

    def section(*words: str) -> list[str]:
        return [line for title, body in sections.items() if any(w in title for w in words) for line in body]

    known = {f.id for f in report.findings}
    unassessed = section("could not be assessed")
    entries = [(m, b) for b in _bullets(unassessed) if (m := _UNASSESSED.search(b))]
    entries += [(m, row) for row in unassessed if (m := _UNASSESSED_ROW.match(row))]
    entries += [(m, line) for line in unassessed if (m := _UNASSESSED_LINE.match(line))]
    for match, entry in entries:
        if match[1] not in known:
            known.add(match[1])
            source = re.search(r"Source: ([^)]{0,500})\)", entry)
            related = re.search(r"related: ([^);]{0,200})", entry)
            report.findings.append(
                Finding(
                    id=match[1],
                    rule_id=match[2],
                    related=tuple(RULE_ID.findall(related[1])) if related else (),
                    type="cannot_assess",
                    severity="note",
                    looked_in=True,
                    sources=parse_sources(source[1]) if source else (),
                )
            )
    report.nothing_found = _listed_rules(section("nothing found"))
    report.skipped = _listed_rules(section("skipped"))
    if not report.findings and not report.nothing_found and not report.skipped:
        raise InputError(
            "This does not look like an LCA Preflight report: no finding headings such as "
            '"#### F-001 · RC-02 …" and no "Nothing found" or "Skipped" section.'
        )
    judged = set(_FINDING_REF.findall("\n".join(section("needs your judgement"))))
    report.findings = [replace(f, needs_judgement=f.id in judged) for f in report.findings]
    report.warnings = "\n".join(section("warnings")).strip()

    row = next((line for line in lines if re.match(r"\| *Findings *\|", line)), "")
    if row:
        # Some reports give the unassessed number a row of its own.
        extra = next((line for line in lines if re.match(r"\| *Could not be assessed *\|", line, re.I)), "")
        report.counts = _stated_counts(f"{row} {' '.join(extra.replace('|', ' ').split())}")
    version = re.search(r"Ruleset (\d+\.\d+\.\d+)", text)
    report.ruleset_version = version[1] if version else ""
    report.has_limits = any("limits" in title for title in sections)
    report.has_ai_statement = any("ai-use" in title or "ai use" in title for title in sections) or any(
        _BOLD_AI_STATEMENT.match(line) for line in lines
    )
    report.prose = _own_words(lines)
    return report


def _own_words(lines: list[str]) -> str:
    """The report without the study text it repeats: no warnings section, evidence lines or quotes."""
    kept, warnings = [], False
    for line in lines:
        if line.startswith("## "):
            warnings = "warnings" in line.lower()
        if not warnings and not re.match(r" {0,3}[-*] +\**Evidence", line):
            kept.append(line)
    return _OTHER_QUOTE.sub(" ", re.sub(r'"[^"\n]*"', " ", "\n".join(kept)))


def _objects(value: Any) -> list[dict[str, Any]]:
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def _strings(value: Any) -> list[str]:
    return [v for v in value if isinstance(v, str)] if isinstance(value, list) else []


def parse_json(text: str) -> Report:
    """Read a JSON report. Differences from review_output.schema.json become problems."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        raise InputError(f"The report is not valid JSON: {error}") from error
    except RecursionError as error:
        raise InputError("The report is nested too deeply to read.") from error
    except ValueError as error:  # json raises this for a number of thousands of digits
        raise InputError("The report holds a number too long to read.") from error
    if not isinstance(data, dict) or "findings" not in data:
        raise InputError('This does not look like an LCA Preflight report: no "findings" list.')
    report = Report("json")
    for fault in sorted(Draft7Validator(rules.schema()).iter_errors(data), key=lambda e: list(map(str, e.path))):
        where = "/".join(map(str, fault.path)) or "top level"
        report.problems.append(Item("schema", "problem", f"{where}: {fault.message[:300]}"))
    for raw in _objects(data.get("findings")):
        source = raw.get("source")
        source = source if isinstance(source, dict) else {}
        document = str(source.get("document", ""))
        report.findings.append(
            Finding(
                id=str(raw.get("id", "?")),
                rule_id=str(raw.get("rule_id", "?")),
                related=tuple(_strings(raw.get("related_rules"))),
                type=str(raw.get("type", "")),
                severity=str(raw.get("severity", "")),
                confidence=str(raw.get("confidence", "")),
                framework=str(raw.get("framework", "")),
                category=str(raw.get("category", "")),
                quotes=tuple(str(e.get("quote", "")) for e in _objects(raw.get("evidence"))),
                looked_in=bool(_strings(raw.get("searched"))),
                sources=parse_sources(f"{document} {source.get('location', '')}") if source else (),
                needs_judgement=raw.get("human_judgement") is True,
            )
        )
    report.nothing_found = _strings(data.get("rules_without_findings"))
    report.skipped = [str(s.get("rule_id", "?")) for s in _objects(data.get("rules_skipped"))]
    report.warnings = "\n".join(_strings(data.get("warnings")))
    run = data.get("run")
    report.ruleset_version = str(run.get("ruleset_version", "")) if isinstance(run, dict) else ""
    report.has_limits = bool(data.get("limits"))
    report.has_ai_statement = bool(data.get("ai_use_statement"))
    own = [str(raw.get(key, "")) for raw in _objects(data.get("findings")) for key in ("explanation", "recommendation")]
    report.prose = re.sub(r'"[^"\n]*"', " ", "\n".join(own + _strings(data.get("limits"))))
    return report


def parse(name: str, text: str) -> Report:
    """Read a report as JSON or Markdown, going by the file name and the first character."""
    if name.lower().endswith(".json") or text.lstrip().startswith("{"):
        return parse_json(text)
    return parse_markdown(text)
