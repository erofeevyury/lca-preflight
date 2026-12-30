"""Checks on a study's wording: consistency across parts, missing wording and hidden text."""

from __future__ import annotations

import re
from bisect import bisect_left, bisect_right
from collections.abc import Iterable
from decimal import Decimal

from . import topics
from .document import Document, Sentence, Table, caption_at
from .results import Item
from .tables import check_tables, is_total_label
from .textio import printable
from .values import clean_cell, parse_number

SUMMARY_SECTIONS = ("abstract", "summary", "conclusion")

_FU = re.compile(
    r"\bfunctional unit(?: \(FU\))?(?: (?:of (?:this|the) (?:study|analysis|assessment)|used|chosen|considered"
    r"|adopted))?,? ?(?:(?:is|was) (?:defined as|set to|set as)|defined as|is|was|being|:|=):? "
    r"(?P<value>[^.;:]{3,200})",
    re.IGNORECASE,
)
_REFERENCE_FLOW = re.compile(
    r"\breference flows?(?: \(RF\))? ?(?:is|are|was|were|:|=):? (?P<value>[^.;:]{3,200})", re.IGNORECASE
)
_BASIS = re.compile(r"\bper (?:(?:one|a|an|each|1) )?(?P<word>[A-Za-z]{2,20})", re.IGNORECASE)
_FIGURE_OR_TABLE = re.compile(
    r"\b(Tables?|Figures?|Figs?\.) ?"
    r"(S?\d+(?:\.\d+)?[a-z]?(?:(?: ?, ?| and | ?& ?)S?\d+(?:\.\d+)?[a-z]?)*)"
)
_IMAGE_CAPTION = re.compile(r"!\[ *(Table|Figure|Fig\.) +(S?\d+(?:\.\d+)?[a-z]?)", re.IGNORECASE)
_PERCENT = re.compile(r"(?<![\w.,])(\d{1,3}(?:\.\d+)?) ?(?:%|per ?cent\b|percent\b)", re.IGNORECASE)
# A number in running text, with or without thousands separators ("1,234.5" or "1 234").
_GROUPED = r"(?:\d{1,3}(?:[, ]\d{3})+|\d+)(?:\.\d+)?"
# Mass units are read as written: "mg" is a milligram and "Mg" a megagram (a tonne). "MT" is left out,
# because it can mean a metric tonne or a million tonnes.
_MASS = r"(?-i:[kK][gG]|mg|Mg|kt|Mt|Gt|[gG]|[tT](?:onnes?)?)"
_GRAMS = {
    "mg": Decimal("0.001"),
    "g": Decimal(1),
    "kg": Decimal(1_000),
    "Mg": Decimal(1_000_000),
    "kt": Decimal(1_000_000_000),
    "Mt": Decimal(1_000_000_000_000),
    "Gt": Decimal(1_000_000_000_000_000),
}
# Carbon dioxide, not just "CO": "kg concrete" and "g COD" are not climate masses. Text taken from a PDF
# may lose the 2 of "CO2e", which leaves "CO e".
_CO2 = r"CO(?: ?(?:2|₂|<sub>2</sub>|~2~|\$?_\{?2)|(?=[ \-‐‑–]?(?:e(?![a-z])|eq(?![a-z])|equiv)))"
_CLIMATE = re.compile(rf"(?<![\w.,])(-?{_GROUPED}) ?({_MASS}) ?(?:of )?{_CO2}", re.IGNORECASE)
_DECIMAL_COMMA_IN_TEXT = re.compile(rf"(?<![\d,])\d+,\d{{1,2}} ?(?:%|per ?cent|{_MASS} ?(?:of )?{_CO2})", re.IGNORECASE)
# Words that say a number is rounded: "about 5,300 kg".
_ROUNDED = re.compile(
    r"(?:\b(?:about|approximately|approx\.|around|roughly|nearly|almost|circa|ca\.)|[~≈]) ?$", re.IGNORECASE
)
_CO2_ONLY = re.compile(
    rf"(?<![A-Za-z]){_MASS} ?(?:of )?CO(?:2|₂)(?![ \-‐‑–]{{0,2}}(?:e(?![a-z])|eq|equiv))"
    r"(?! ?(?:or|and|/) ?CO(?:2|₂)[ \-‐‑–]{0,2}(?:e(?![a-z])|eq|equiv))",  # "CO2 or CO2e" says which is which
    re.IGNORECASE,
)
_BOUNDARY = re.compile(r"\b(cradle|gate)[- ]to[- ](gate|grave|cradle)\b", re.IGNORECASE)
_CUT_OFF_STYLE = re.compile(
    r"free of (?:environmental )?burdens?|burden[- ]free|cut[- ]off (?:approach|method|allocation|rule for recycl)"
    r"|recycled[- ]content (?:approach|method)",
    re.IGNORECASE,
)
_CREDIT_STYLE = re.compile(
    r"avoided (?:burdens?|impacts?|emissions?|production)|\bsubstitut\w*|system expansion|\bcredit(?:ed|s)?\b",
    re.IGNORECASE,
)
_UNNAMED_DATABASE = re.compile(
    r"\b(?:a|an|the) (?:commercial|proprietary|industry|in-house|public|national|literature) "
    r"(?:(?:LCI|life cycle inventory) )?database",
    re.IGNORECASE,
)
_VERSION = re.compile(r"\bv(?:ersion)?\.? ?\d|\b\d+\.\d+|\b(?:19|20)\d{2}\b|^[- ]?\d{1,2}\b", re.IGNORECASE)
_VERSION_BEFORE = re.compile(r"\bv(?:ersion)?\.? ?\d[\d.]*(?: of)?(?: the)? ?$", re.IGNORECASE)
_DATA_SENTENCE = re.compile(r"\b(data|datasets?|databases?|inventor\w+|suppliers?)\b", re.IGNORECASE)
_NEGATED = re.compile(r"\b(not|rather than|instead of|unlike)\b", re.IGNORECASE)
_MAX_TOTAL_COLUMNS = 50
_MAX_TOTAL_ROWS = 20
_MAX_NAMED_ROWS = 200  # per table
_MAX_TRACED_ROWS = 2_000  # per study
_MAX_TRACED_VALUES = 1_000  # percentages traced to single table rows, to bound the time taken
_MAX_DIFFERENCES = 20_000
_MAX_WORDINGS = 20
_LATEX = re.compile(r"\\begin\{(?:document|tabular|table|abstract)\}")
_CLIMATE_UNIT = re.compile(rf"(?<![A-Za-z])({_MASS}) ?(?:of )?{_CO2}", re.IGNORECASE)
_GWP_REPORT = re.compile(
    r"\bAR[3-6]\b|assessment report|IPCC[^.]{0,60}\b(?:2001|2007|2013|2014|2019|2021)\b", re.IGNORECASE
)


def _plain(text: str) -> str:
    """Sentence text without emphasis marks and with ordinary spaces."""
    return " ".join(text.replace("**", "").replace("__", "").replace("`", "").replace("*", "").split())


def _words(text: str) -> set[str]:
    words = set()
    for word in re.findall(r"[a-z]+", text.lower()):
        if word.endswith("ies") and len(word) > 4:
            word = word[:-3] + "y"
        elif word.endswith("s") and not word.endswith("ss") and len(word) > 3:
            word = word[:-1]
        words.add(word)
    return words


def _is_summary(section: str) -> bool:
    return any(word in section.lower() for word in SUMMARY_SECTIONS)


def _is_references(section: str) -> bool:
    return section.lower().strip() in {"references", "bibliography"}


def _statements(pattern: re.Pattern[str], sentences: Iterable[Sentence]) -> list[tuple[str, str, Sentence]]:
    """(normalised value, value as written, sentence) for each statement the pattern finds."""
    found = []
    for sentence in sentences:
        for match in pattern.finditer(_plain(sentence.text)):
            written = match["value"].strip(" \"'“”*_")
            normal = " ".join(
                w for w in re.findall(r"[a-z0-9]+", written.lower()) if w not in {"a", "an", "the", "one"}
            )
            if normal:
                found.append((normal, written, sentence))
    return found


def _differing(found: list[tuple[str, str, Sentence]]) -> list[tuple[str, str, Sentence]]:
    """One statement per wording; a wording contained in another counts as the same."""
    kept: list[tuple[str, str, Sentence]] = []
    for normal, written, sentence in found:
        if len(kept) < _MAX_WORDINGS and not any(
            f" {normal} " in f" {k} " or f" {k} " in f" {normal} " for k, _, _ in kept
        ):
            kept.append((normal, written, sentence))
    return kept


def check_functional_unit(doc: Document) -> list[Item]:
    """Hints on a functional unit worded two ways, or results given on another basis."""
    items: list[Item] = []
    stated = _statements(_FU, doc.sentences)
    for pattern, check, name in (
        (_FU, "fu-statements", "functional unit"),
        (_REFERENCE_FLOW, "reference-flow-statements", "reference flow"),
    ):
        different = _differing(_statements(pattern, doc.sentences))
        if len(different) > 1:
            listed = "; ".join(f'"{w}" (line {s.line})' for _, w, s in different[:4])
            items.append(
                Item(
                    check,
                    "hint",
                    f"The {name} is worded in different ways: {listed}. Check they mean the same.",
                    line=different[1][2].line,
                    rules=("GS-02",),
                )
            )
    if not stated:
        return items
    unit_words = set().union(*(_words(written) for _, written, _ in stated))
    candidates = [(s.line, _plain(s.text)) for s in doc.sentences if topics.IMPACT_WORDS.search(s.text)]
    candidates += [(t.line, _plain(" ".join([t.caption, *t.header]))) for t in doc.tables]
    seen: set[str] = set()
    for line, text in sorted(candidates):
        for match in _BASIS.finditer(text):
            word = match["word"].lower()
            if word in {"se", "the"} or text[: match.start()].lower().endswith("as "):
                continue
            basis = next(iter(_words(word)), word)
            if basis in seen or word in topics.FACTOR_BASES or basis in topics.FACTOR_BASES:
                continue
            seen.add(basis)
            if basis in unit_words or basis in {"unit", "fu", "functional"}:
                continue
            items.append(
                Item(
                    "result-basis",
                    "hint",
                    f'Something is given per "{match["word"]}", but the functional unit reads '
                    f'"{stated[0][1]}". If they mean the same, the study should say so.',
                    line=line,
                    rules=("GS-02", "RC-02"),
                    evidence=text,
                )
            )
    return items


def check_references(doc: Document) -> list[Item]:
    """Hints for a table or figure that is referred to but has no caption in the file."""
    captions: set[str] = set()
    for index, line in enumerate(doc.lines):
        for match in (caption_at(doc.lines, index), _IMAGE_CAPTION.search(line)):
            if match:
                captions.add(f"{'table' if match[1].lower().startswith('tab') else 'figure'} {match[2].lower()}")
    items: list[Item] = []
    seen: set[str] = set()
    for number, line in enumerate(doc.lines, start=1):
        if _is_references(doc.section_of(number)):
            continue
        for match in _FIGURE_OR_TABLE.finditer(_plain(line)):
            kind = "table" if match[1].lower().startswith("tab") else "figure"
            for label in re.findall(r"S?\d+(?:\.\d+)?[a-z]?", match[2]):
                key = f"{kind} {label.lower()}"
                base = key.rstrip("abcdefgh")
                if key in seen or key in captions or base in captions:
                    continue
                seen.add(key)
                items.append(
                    Item(
                        "missing-table-or-figure",
                        "hint",
                        f"{kind.title()} {label} is referred to, but this file has no caption for it. Check "
                        "that it exists (for example in the supplement) and that you submit it.",
                        line=number,
                        ref=f"{kind.title()} {label}",
                        rules=("RC-04",),
                    )
                )
    return items


def _table_percentages(doc: Document) -> list[Decimal]:
    values = []
    for table in doc.tables:
        for row in table.rows:
            for column, cell in enumerate(row.cells[1:], start=1):
                number = parse_number(cell)
                header = clean_cell(table.header[column]) if column < len(table.header) else ""
                if number and (number.percent or "%" in header):
                    values.append(abs(number.value))
    return values


def _from_totals(doc: Document) -> list[Decimal]:
    """Percentages that follow from a total row: between totals, and each part as a share of its total."""
    derived = []
    for table in doc.tables:
        found = [i for i, row in enumerate(table.rows) if is_total_label(clean_cell(row.cells[0] if row.cells else ""))]
        for index in found[:_MAX_TOTAL_ROWS]:
            row = table.rows[index]
            totals = {c: n.value for c, cell in enumerate(row.cells) if c and (n := parse_number(cell))}
            if len(totals) <= _MAX_TOTAL_COLUMNS:
                for i, first in totals.items():
                    for j, second in totals.items():
                        if i != j and second != 0:
                            derived += [abs(first / second) * 100, abs(1 - first / second) * 100]
            for part in table.rows[:index]:
                for column, total in totals.items():
                    number = parse_number(part.cells[column]) if column < len(part.cells) else None
                    if number and total != 0:
                        derived.append(abs(number.value / total) * 100)
    return derived


class _RowChanges:
    """Changes within one table row, as percentages, for rows whose label a sentence mentions.

    Each row is worked out once, and only when a sentence names it, so large tables stay fast.
    """

    def __init__(self, doc: Document) -> None:
        self._rows: list[tuple[set[str], list[Decimal]]] = []
        for table in doc.tables:
            for row in table.rows[:_MAX_NAMED_ROWS]:
                label = _words(clean_cell(row.cells[0] if row.cells else "")) - {"and", "of", "the", "total", "sum"}
                numbers = [n.value for n in map(parse_number, row.cells[1:_MAX_TOTAL_COLUMNS]) if n is not None]
                if label and len(numbers) > 1:
                    self._rows.append((label, numbers))
        self.cut_short = len(self._rows) > _MAX_TRACED_ROWS
        del self._rows[_MAX_TRACED_ROWS:]
        self._changes: dict[int, list[Decimal]] = {}

    def matches(self, value: str, said: set[str]) -> bool:
        for index, (label, numbers) in enumerate(self._rows):
            if len(label & said) * 2 < len(label):
                continue
            if index not in self._changes:
                ratios = [
                    first / second
                    for i, first in enumerate(numbers)
                    for j, second in enumerate(numbers)
                    if i != j and second != 0
                ]
                self._changes[index] = sorted({abs(x) * 100 for x in ratios} | {abs(1 - x) * 100 for x in ratios})
            if _matches(value, self._changes[index]):
                return True
        return False


def _climate_tables(doc: Document) -> list[tuple[Table, str]]:
    """Tables whose caption and headings name one climate mass unit."""
    found = []
    for table in doc.tables:
        units = {_grams("1", u): u for u in _CLIMATE_UNIT.findall(" ".join([table.caption, *table.header]))}
        if len(units) == 1:
            found.append((table, next(iter(units.values()))))
    return found


def _table_grams(doc: Document) -> list[Decimal]:
    """The cells of the climate tables, in grams."""
    return [
        abs(_grams(str(n.value), unit))
        for table, unit in _climate_tables(doc)
        for row in table.rows
        for cell in row.cells[1:]
        if (n := parse_number(cell))
    ]


def _total_differences(doc: Document) -> list[Decimal]:
    """Differences between the totals in a climate table, in grams: "a saving of 5,289 kg"."""
    values: list[Decimal] = []
    for table, unit in _climate_tables(doc):
        totals = [r for r in table.rows if r.cells and is_total_label(clean_cell(r.cells[0]))]
        for row in totals[:_MAX_TOTAL_ROWS]:
            numbers = [n.value for n in map(parse_number, row.cells[1:_MAX_TOTAL_COLUMNS]) if n is not None]
            values += [abs(_grams(str(a - b), unit)) for a in numbers for b in numbers if a > b]
        if len(values) > _MAX_DIFFERENCES:
            break
    return values


def _half_place(number: str, rounded: bool) -> Decimal:
    """Half a unit of the last digit written; in "about 5,300", of the last digit that is not zero."""
    whole, _, fraction = number.partition(".")
    if rounded and not fraction:
        return Decimal(5).scaleb(len(whole) - len(whole.rstrip("0")) - 1)
    return Decimal(5).scaleb(-len(fraction) - 1)


def _within(ordered: list[Decimal], target: Decimal, allowed: Decimal) -> bool:
    """True if the sorted list holds a number no further than ``allowed`` from ``target``."""
    index = bisect_left(ordered, target - allowed)
    return index < len(ordered) and ordered[index] <= target + allowed


def _matches(value: str, ordered: list[Decimal]) -> bool:
    """True if some number in the sorted list rounds to the value as written."""
    places = len(value.partition(".")[2])
    return _within(ordered, Decimal(value), Decimal(5).scaleb(-places - 1) + Decimal("1e-9"))


def _readings(number: str) -> set[str]:
    """ "1 234" is one number, but in "Scenario 2 450 kg" it may be a label and a number: allow both."""
    return {number.replace(",", "").replace(" ", ""), number.rpartition(" ")[2].replace(",", "")}


def _grams(value: str, unit: str) -> Decimal:
    """A mass in grams. ``unit`` is one that _MASS matches."""
    if unit[0] in "tT":  # t, tonne, tonnes
        return Decimal(value) * _GRAMS["Mg"]
    return Decimal(value) * _GRAMS[unit if unit in _GRAMS else unit.lower()]


def check_summary_numbers(doc: Document) -> tuple[list[Item], list[str]]:
    """Hints for percentages and CO2 masses in the abstract or conclusions that the study does not otherwise show."""
    summary = [s for s in doc.sentences if _is_summary(s.section)]
    if not summary:
        return [], ["No abstract, summary or conclusions heading was found, so their numbers were not compared."]
    notes = []
    if any(_DECIMAL_COMMA_IN_TEXT.search(_plain(s.text)) for s in summary):
        notes.append("Numbers written with a decimal comma were not compared.")
    body = [_plain(s.text) for s in doc.sentences if not _is_summary(s.section) and not _is_references(s.section)]
    percentages = sorted(
        [Decimal(m) for text in body for m in _PERCENT.findall(text)] + _table_percentages(doc) + _from_totals(doc)
    )
    cells = sorted(abs(n.value) for t in doc.tables for r in t.rows for c in r.cells[1:] if (n := parse_number(c)))
    stated = [abs(_grams(n, u)) for text in body for v, u in _CLIMATE.findall(text) for n in _readings(v)]
    climate = sorted(stated + _table_grams(doc) + _total_differences(doc))
    rows = _RowChanges(doc)
    if rows.cut_short:
        notes.append(f"Only the first {_MAX_TRACED_ROWS:,} table rows were used to trace percentages.")
    items: list[Item] = []
    seen: set[str] = set()
    seen_masses: set[tuple[str, str]] = set()
    traced = 0
    for sentence in summary:
        text = _plain(sentence.text)
        said = _words(text)
        for value in _PERCENT.findall(text):
            if value in seen:
                continue
            seen.add(value)
            if _matches(value, percentages):
                continue
            traced += 1
            if traced > _MAX_TRACED_VALUES:
                if traced == _MAX_TRACED_VALUES + 1:
                    notes.append(
                        f"More than {_MAX_TRACED_VALUES} percentages were not found elsewhere in the study; "
                        "the ones after that were not checked."
                    )
            elif not rows.matches(value, said):
                items.append(
                    Item(
                        "summary-number",
                        "hint",
                        f'"{value}%" under "{sentence.section}" does not appear elsewhere in the study and does '
                        "not follow from the tables' totals. Check where it comes from.",
                        line=sentence.line,
                        rules=("RC-03",),
                        evidence=text,
                    )
                )
        for match in _CLIMATE.finditer(text):
            value, unit = match.groups()
            rounded = bool(_ROUNDED.search(text[max(0, match.start() - 20) : match.start()]))
            found = False
            for number in _readings(value.lstrip("-")):
                half = _half_place(number, rounded) + Decimal("1e-9")
                found = found or _within(cells, Decimal(number), half)
                found = found or _within(climate, _grams(number, unit), _grams(str(half), unit))
            if not found and (value, unit) not in seen_masses:
                items.append(
                    Item(
                        "summary-number",
                        "hint",
                        f'"{value} {unit} CO2…" under "{sentence.section}" was not found elsewhere in the study.',
                        line=sentence.line,
                        rules=("RC-03",),
                        evidence=text,
                    )
                )
            seen_masses.add((value, unit))
    return items, notes


def check_wording(doc: Document) -> list[Item]:
    """Word searches for topics a study should cover, and sources named without a version."""
    items: list[Item] = []
    text = _plain(doc.visible)
    for topic, rule, pattern, condition in topics.TOPICS:
        if not re.search(pattern, text, re.IGNORECASE):
            extra = f" This {condition}." if condition else ""
            items.append(
                Item(
                    "no-wording",
                    "hint",
                    f"No wording about {topic} was found. This is a word search: the study may use other words.{extra}",
                    ref=topic,
                    rules=(rule,),
                )
            )
    for name, pattern, flags in topics.SOURCES:
        mentions = [
            (s, m)
            for s in doc.sentences
            if not _is_references(s.section)
            for m in re.finditer(pattern, _plain(s.text), flags)
        ]
        if mentions and not any(
            _VERSION.search(_plain(s.text)[m.end() : m.end() + 30])
            or _VERSION_BEFORE.search(_plain(s.text)[max(0, m.start() - 30) : m.start()])
            for s, m in mentions
        ):
            items.append(
                Item(
                    "no-version",
                    "hint",
                    f"{name} is named without a version or year.",
                    line=mentions[0][0].line,
                    ref=name,
                    rules=(topics.VERSION_RULES.get(name, "IA-01"),),
                    evidence=_plain(mentions[0][0].text),
                )
            )
    for sentence in doc.sentences:
        plain = _plain(sentence.text)
        named = any(re.search(p, plain, f) for _, p, f in topics.SOURCES)
        if _UNNAMED_DATABASE.search(plain) and not named:
            items.append(
                Item(
                    "unnamed-database",
                    "hint",
                    "A database is mentioned but not named.",
                    line=sentence.line,
                    rules=("LI-01",),
                    evidence=plain,
                )
            )
    gwp = next((s for s in doc.sentences if "GWP" in s.text), None)
    if gwp and not _GWP_REPORT.search(text):
        items.append(
            Item(
                "gwp-without-report",
                "hint",
                "GWP is used, but no IPCC assessment report (for example AR6) is named for the factors.",
                line=gwp.line,
                rules=("IA-02",),
                evidence=_plain(gwp.text),
            )
        )
    co2 = [(s.line, _plain(s.text)) for s in doc.sentences]
    co2 += [(t.line, _plain(" ".join([t.caption, *t.header]))) for t in doc.tables]
    for line, plain in co2:
        if _CO2_ONLY.search(plain):
            items.append(
                Item(
                    "co2-without-eq",
                    "hint",
                    "A mass is written as CO2, not CO2-equivalents. Check which one is meant.",
                    line=line,
                    rules=("IA-02",),
                    evidence=plain,
                )
            )
    return items


def check_contradictions(doc: Document) -> list[Item]:
    """Hints for two boundaries or approaches, possible double counting and repeated sentences."""
    items: list[Item] = []
    boundaries: dict[str, int] = {}
    approaches: dict[str, int] = {}
    cut_off = credit = None
    for sentence in doc.sentences:
        if _is_references(sentence.section):
            continue
        plain = _plain(sentence.text)
        cut_off = cut_off or (sentence.line if _CUT_OFF_STYLE.search(plain) else None)
        credit = credit or (sentence.line if _CREDIT_STYLE.search(plain) else None)
        if _NEGATED.search(plain):
            continue
        if not _DATA_SENTENCE.search(plain):
            for match in _BOUNDARY.finditer(plain):
                boundaries.setdefault(f"{match[1]}-to-{match[2]}".lower(), sentence.line)
        for word in ("attributional", "consequential"):
            if word in plain.lower():
                approaches.setdefault(word, sentence.line)
    for found, check, rule, what in (
        (boundaries, "two-boundaries", "SB-01", "system boundary"),
        (approaches, "two-approaches", "GS-06", "modelling approach"),
    ):
        if len(found) > 1:
            listed = ", ".join(f"{term} (line {line})" for term, line in found.items())
            items.append(
                Item(
                    check,
                    "hint",
                    f"More than one {what} is mentioned: {listed}. Check they do not contradict.",
                    line=sorted(found.values())[1],
                    rules=(rule,),
                )
            )
    if cut_off and credit:
        items.append(
            Item(
                "cutoff-and-credit",
                "hint",
                f"Burden-free recycled input (line {cut_off}) and credits or substitution (line {credit}) are both "
                "mentioned. Check that no benefit is counted twice.",
                line=max(cut_off, credit),
                rules=("LI-05",),
            )
        )
    repeated: dict[str, list[Sentence]] = {}
    for sentence in doc.sentences:
        if not _is_summary(sentence.section) and len(sentence.text.split()) >= 10:
            repeated.setdefault(_plain(sentence.text).lower(), []).append(sentence)
    by_lines: dict[tuple[int, ...], list[Sentence]] = {}  # one item for a repeated paragraph, not one per sentence
    for group in repeated.values():
        if len(group) > 1:
            by_lines.setdefault(tuple(s.line for s in group), []).append(group[0])
    for lines, sentences in by_lines.items():
        what = "The same sentence appears" if len(sentences) == 1 else f"{len(sentences)} sentences appear"
        items.append(
            Item(
                "repeated-sentence",
                "hint",
                f"{what} more than once (lines " + ", ".join(str(line) for line in lines) + ").",
                line=lines[1],
                rules=("RC-02",),
                evidence=sentences[0].text,
            )
        )
    return items


def hidden_text(doc: Document) -> list[Item]:
    """HTML comments, invisible characters and text that reads like an instruction to an AI tool."""
    items = [
        Item(
            "hidden-comment",
            "hint",
            "An HTML comment does not show when the file is rendered. Check it.",
            line=line,
            evidence=text,
        )
        for line, text in doc.comments
        if text
    ]
    for number, line in enumerate(doc.raw.split("\n"), start=1):
        codes = sorted({f"U+{ord(c):04X}" for c in topics.INVISIBLE.findall(line)})
        if codes:
            items.append(
                Item(
                    "invisible-characters",
                    "hint",
                    f"Invisible characters ({', '.join(codes[:6])}) are in this line.",
                    line=number,
                    evidence=printable(line),
                )
            )
    starts = [0, *(m.end() for m in re.finditer("\n", doc.raw))]
    flagged: set[int] = set()
    for match in topics.AI_INSTRUCTION.finditer(doc.raw):
        number = bisect_right(starts, match.start())
        if number in flagged:  # one item for a line, however often it repeats itself
            continue
        flagged.add(number)
        end = doc.raw.find("\n", match.end())
        first = max(starts[number - 1], match.start() - 60)
        last = min(end if end >= 0 else len(doc.raw), match.end() + 100)
        items.append(
            Item(
                "ai-instruction",
                "hint",
                "This looks like an instruction to an AI tool. Remove it before you submit, and do not follow it.",
                line=number,
                evidence=printable(doc.raw[first:last]),
            )
        )
    return items


def check_study(doc: Document) -> tuple[list[Item], list[str]]:
    """All study checks, and notes on what could not be checked."""
    items, notes = check_tables(doc)
    summary_items, summary_notes = check_summary_numbers(doc)
    items += summary_items
    items += check_functional_unit(doc)
    items += check_references(doc)
    items += check_wording(doc)
    items += check_contradictions(doc)
    items += hidden_text(doc)
    notes += summary_notes
    if _LATEX.search(doc.raw):
        notes.append("This looks like LaTeX, which is not read as such. Convert it first: pandoc main.tex -s -t gfm.")
    notes.append("Figures, images and equations are not read. Nothing is compared with databases or recalculated.")
    return items, notes
