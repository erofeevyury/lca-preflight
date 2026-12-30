"""Arithmetic on the study's own tables: column sums, row sums, shares and units."""

from __future__ import annotations

import re
from collections.abc import Sequence
from decimal import Decimal
from functools import reduce

from .document import Document, Table, caption_at
from .results import Item
from .values import EXACT, Number, clean_cell, is_decimal_comma, is_missing, parse_number, show

_TOTAL = re.compile(r"(?:grand |overall |net |gross )?(?:total|sum)\b", re.IGNORECASE)
# Measured quantities whose names start with "total". They are not sums of the rows above them.
_TOTAL_PARAMETER = re.compile(
    r"total (?:nitrogen|phosphorus|phosphorous|organic carbon|suspended|dissolved|solids|kjeldahl|hardness"
    r"|petroleum)\b",
    re.IGNORECASE,
)
_SUBTOTAL = re.compile(r"sub-?totals?\b", re.IGNORECASE)
_ENDS_WITH_TOTAL = re.compile(r"\btotals?(?: ?\([^()]*\))? *$", re.IGNORECASE)  # "Production total (A1-A3)"
_SUB_ROW = re.compile(r"(?:of which|thereof|incl\b|incl\.|including|[-–↳•] )", re.IGNORECASE)
_PARTIAL_TOTAL = re.compile(r"\b(excl\w*|without|except|only|biogenic|fossil|incl\w*)", re.IGNORECASE)
_MODULE_RANGE = re.compile(r"\b[A-D]\d ?[-–] ?[A-D]?\d\b")  # an "A1-A3" column repeats the modules it covers
_MAX_TOTAL_ROWS = 20
# Headings of columns whose values must not be added up.
_LABEL_COLUMN = re.compile(
    r"(?:(?:.* )?(?:id|no\.)|(?:reference |base )?year|units?|rank)(?: ?\([^()]*\))?|unit (?!process).*",
    re.IGNORECASE,
)
_NOT_ADDITIVE = re.compile(
    r"\b(mean|average|avg|median|ratio|factor|efficiency|intensity|lifetime|rank|difference"
    r"|change|reduction|saving|increase|decrease)\b",
    re.IGNORECASE,
)
# "Climate change" and "land use change" name impacts, not differences.
_IMPACT_NAMES = re.compile(r"\b(?:climate|land[ -]?use|land[ -]?transformation)[ -]change\b", re.IGNORECASE)
# A "%" column with one of these words in its heading holds percentages of different things, not shares.
_PERCENT_NOT_SHARE = re.compile(
    r"\b(mean|average|avg|median|ratio|factor|efficiency|intensity|difference|change|reduction|saving|increase"
    r"|decrease)s?\b",
    re.IGNORECASE,
)
_SHARE = re.compile(r"\b(share|contribution|percentage|of total|breakdown)\b", re.IGNORECASE)
_AMBIGUOUS_COMMA = re.compile(r"\d,\d{3}")  # thousands in English, decimals where the comma marks them
_UNIT = re.compile(
    r"(?<![A-Za-z])(kg|mg|µg|g|t(?!-?shirts?\b)|tonnes?|kWh|MWh|GWh|Wh|MJ|GJ|TJ|kJ|L|l|litres?|liters?|mL|ml"
    r"|m3|m³|m2|m²|km|tkm|pkm|vkm|ha|CTUe|CTUh|Pt|mPt|kBq|DALY|CO2|CO₂|EUR|USD)(?![A-Za-z])"
)
_ABBREVIATION_DOTS = re.compile(r"\b(?:e\.g|i\.e)\.")  # the "g" in "e.g." is not a gram
_UNITLESS = re.compile(
    r"\b(number|count|share|score|ratio|index|dimensionless|unitless|rating|rank)\b|%", re.IGNORECASE
)
_TABLE_MENTION = re.compile(r"\bTable (S?\d{1,4}(?:\.\d{1,4})?[a-z]?)")
_UNIT_SPELLINGS = (
    (re.compile(r"co2[ .-]*(?:equivalents?|equiv|eqv|eq|e)(?![a-z])\.?", re.IGNORECASE), "CO2eq"),
    (re.compile(r"(?<![a-z])(?:litres?|liters?)(?![a-z])", re.IGNORECASE), "l"),
    (re.compile(r"(?<![a-z])tonnes?(?![a-z])", re.IGNORECASE), "t"),
)
_MAX_TERMS = 12


def _label(cells: tuple[str, ...]) -> str:
    return clean_cell(cells[0]) if cells else ""


def _cell(cells: tuple[str, ...], column: int) -> str:
    return cells[column] if column < len(cells) else ""


def is_total_label(label: str) -> bool:
    """True for "Total", "Sum of stages" and the like, but not for a parameter such as "Total nitrogen"."""
    return bool(_TOTAL.match(label)) and not _TOTAL_PARAMETER.match(label)


def _starts_as_summary(label: str) -> bool:
    return is_total_label(label) or bool(_SUBTOTAL.match(label))


def _is_summary(label: str) -> bool:
    """Wider than ``_starts_as_summary``: also "Production subtotal" and "Stage total"."""
    if _starts_as_summary(label) or _SUBTOTAL.search(label):
        return True
    return bool(_ENDS_WITH_TOTAL.search(label)) and not _TOTAL_PARAMETER.search(label)


def _not_summed(header: str) -> bool:
    """True for a column whose heading says its values must not be added up."""
    if _LABEL_COLUMN.fullmatch(header):
        return True
    if _SHARE.search(header):
        return False
    words = _IMPACT_NAMES.sub(" ", header)
    if "%" in header:
        return bool(_PERCENT_NOT_SHARE.search(words))
    return bool(_NOT_ADDITIVE.search(words))


def _is_share_heading(header: str) -> bool:
    return "%" in header or bool(_SHARE.search(header))


def _arithmetic(parts: Sequence[Number], total: Decimal) -> str:
    terms = [f"({show(p.value)})" if p.value < 0 else show(p.value) for p in parts]
    if len(terms) > _MAX_TERMS:
        terms = [*terms[:_MAX_TERMS], f"… {len(terms) - _MAX_TERMS} more"]
    return f"{' + '.join(terms)} = {show(total)}"


def _zero() -> Number:
    return Number(Decimal(0), Decimal(0), False, "", "0")


def _column_values(table: Table, rows: list[int], column: int) -> list[Number] | None:
    """Numbers of the given rows, blank and dash cells as zero; None if a cell is something else."""
    values = []
    for index in rows:
        cell = _cell(table.rows[index].cells, column)
        number = parse_number(cell)
        if number is None and not is_missing(cell):
            return None
        values.append(number or _zero())
    return values


def _sum(values: Sequence[Number]) -> Decimal:
    return reduce(EXACT.add, (v.value for v in values), Decimal(0))


def _gap(value: Decimal, expected: Decimal) -> Decimal:
    """How far apart two numbers are, exactly."""
    return EXACT.subtract(value, expected).copy_abs()


def _rounding(values: Sequence[Number]) -> Decimal:
    """How far a sum may be off because each number is rounded to the digits shown."""
    return reduce(EXACT.add, (v.tolerance for v in values), Decimal(0))


def _fits(values: Sequence[Number], total: Number) -> bool:
    """True if the parts add to the total within the rounding of every number shown."""
    return _gap(_sum(values), total.value) <= _rounding([*values, total])


def _present(values: Sequence[Number]) -> int:
    return sum(v.text != "0" for v in values)


def _unit_key(unit: str) -> str:
    """One key per unit, so that "kg CO2e", "kg CO2-eq" and "kg CO₂ eq." count as the same."""
    key = unit.translate(str.maketrans("₂²³", "223"))
    for pattern, spelling in _UNIT_SPELLINGS:
        key = pattern.sub(spelling, key)
    return re.sub(r"[ .·^-]", "", key).replace("L", "l")


def _units_of(values: Sequence[Number]) -> set[str]:
    return {_unit_key(v.unit) for v in values if v.unit}


def _is_share_column(header: str, values: list[Number]) -> bool:
    numbers = [v for v in values if v.text != "0"]
    return _is_share_heading(header) or (bool(numbers) and all(v.percent for v in numbers))


def _is_heading_row(cells: tuple[str, ...]) -> bool:
    """A second heading line, such as a row of units: no row label and no number."""
    return not _label(cells) and all(parse_number(cell) is None for cell in cells[1:])


def _row_groups(labels: list[str], headings: set[int], total_row: int) -> list[list[int]]:
    """Which rows a total may add up, the likeliest reading first.

    A table may have subtotals, section totals or "of which" rows, so a total is reported
    only when it fits none of these readings.
    """
    groups: list[list[int]] = []
    for is_summary in (_is_summary, _starts_as_summary):
        summaries = [i for i in range(total_row) if is_summary(labels[i])]
        parts = [i for i in range(total_row) if i not in headings and not is_summary(labels[i])]
        groups.append(parts)
        if summaries:
            section = [i for i in parts if i > summaries[-1]]
            groups += [section, summaries + section]
    groups += [
        [i for i in group if not _SUB_ROW.match(labels[i])]
        for group in groups
        if any(_SUB_ROW.match(labels[i]) for i in group)
    ]
    return [group for group in groups if group]


def _check_total(
    table: Table, column: int, header: str, groups: list[list[int]], total_row: int, total: Number, notes: set[str]
) -> Item | None:
    """Compare one total cell with the rows it may add up."""
    readings = [_column_values(table, group, column) for group in groups]
    if not readings:
        return None
    main = readings[0]
    if main is None:
        notes.add(f'{table.label}, column "{header}": not summed, some cells are not plain numbers.')
        return None
    usable = [values for values in readings if values is not None and _present(values) >= 2]
    if not usable or len(_units_of([*main, total])) > 1:
        return None
    if any(values is not None and _fits(values, total) for values in readings):
        return None
    parts = min(usable, key=lambda values: _gap(_sum(values), total.value))
    added = _sum(parts)
    row = table.rows[total_row]
    return Item(
        "table-sum",
        "mismatch",
        f'{table.label}, column "{header}": the rows add to {show(added)}, but "{_label(row.cells)}" says '
        f"{total.text}. {_arithmetic(parts, added)}",
        line=row.line,
        ref=table.label,
        rules=("RC-02",),
    )


def _check_columns(table: Table, decimal_commas: bool, items: list[Item], notes: set[str]) -> None:
    labels = [_label(row.cells) for row in table.rows]
    totals: list[int] = []
    for index, label in enumerate(labels):
        if not is_total_label(label):
            continue
        if _PARTIAL_TOTAL.search(label):
            notes.add(f'{table.label}: "{label}" was not summed, because it may cover only part of the rows.')
        elif len(totals) < _MAX_TOTAL_ROWS:
            totals.append(index)
    headings = {i for i, row in enumerate(table.rows) if _is_heading_row(row.cells)}
    groups = {total_row: _row_groups(labels, headings, total_row) for total_row in totals}
    for column in range(1, len(table.header)):
        header = clean_cell(table.header[column])
        cells = [_cell(row.cells, column) for row in table.rows]
        if _not_summed(header):
            if any(parse_number(cells[t]) is not None for t in totals):
                notes.add(
                    f'{table.label}, column "{header}": not summed, because the heading suggests values '
                    "that should not be added."
                )
            continue
        if decimal_commas and any(_AMBIGUOUS_COMMA.search(cell) for cell in cells):
            notes.add(f'{table.label}, column "{header}": not summed, because decimal commas are not read.')
            continue
        for total_row in totals:
            total = parse_number(cells[total_row])
            if total is None:
                if is_decimal_comma(cells[total_row]):
                    notes.add(f"{table.label}: decimal commas are not read, so this table was not summed.")
                continue
            item = _check_total(table, column, header, groups[total_row], total_row, total, notes)
            if item:
                items.append(item)
        data_rows = [i for i in range(len(table.rows)) if i not in headings and not _is_summary(labels[i])]
        values = _column_values(table, data_rows, column)
        if values is None or _present(values) < 2:
            data_rows = [i for i in range(len(table.rows)) if i not in headings and not _starts_as_summary(labels[i])]
            values = _column_values(table, data_rows, column)
        if values is not None and _is_share_column(header, values):
            _check_share(table, column, header, values, totals, items)


def _check_share(
    table: Table, column: int, header: str, values: list[Number], totals: list[int], items: list[Item]
) -> None:
    present = [v for v in values if v.text != "0"]
    if len(present) < 2:
        return
    allowed = _rounding(values)
    if totals:
        row = table.rows[totals[-1]]
        total = parse_number(_cell(row.cells, column))
        if total is None:
            return
        shown, value, line = total.text, total.value, row.line
        allowed = EXACT.add(allowed, total.tolerance)
        if not (_SHARE.search(header) or (all(v.percent for v in present) and 90 <= value <= 110)):
            return
    else:
        value = _sum(values)
        if not (_SHARE.search(header) and 90 <= value <= 110):
            return
        shown, line = show(value), table.line
    if _gap(value, Decimal(100)) > allowed:
        items.append(
            Item(
                "share-total",
                "mismatch",
                f'{table.label}, column "{header}": the shares come to {shown.rstrip("% ")}%, not 100%.',
                line=line,
                ref=table.label,
                rules=("RC-02",),
            )
        )


def _check_row_totals(table: Table, decimal_commas: bool, items: list[Item], notes: set[str]) -> None:
    last = len(table.header) - 1
    total_header = clean_cell(table.header[last]) if table.header else ""
    if last < 3 or not is_total_label(total_header):
        return
    if _PARTIAL_TOTAL.search(total_header):
        notes.add(
            f'{table.label}, column "{total_header}": rows were not summed, because it may cover only some columns.'
        )
        return
    headers = [clean_cell(cell) for cell in table.header]
    share_total = _is_share_heading(total_header)
    columns = [
        c for c in range(1, last) if not _not_summed(headers[c]) and (share_total or not _is_share_heading(headers[c]))
    ]
    aggregates = {c for c in columns if _is_summary(headers[c]) or _MODULE_RANGE.search(headers[c])}
    variants = [columns, [c for c in columns if c not in aggregates]] if aggregates else [columns]
    for row in table.rows:
        total = parse_number(_cell(row.cells, last))
        if total is None:
            continue
        if decimal_commas and any(_AMBIGUOUS_COMMA.search(cell) for cell in row.cells[1:]):
            notes.add(f"{table.label}: decimal commas are not read, so some rows were not summed.")
            continue
        readings = []
        for variant in variants:
            cells = [_cell(row.cells, c) for c in variant]
            if any(parse_number(c) is None and not is_missing(c) for c in cells):
                continue
            parts = [parse_number(c) or _zero() for c in cells]
            readings.append(parts if total.percent else [p for p in parts if not p.percent])
        usable = [p for p in readings if _present(p) >= 2 and len(_units_of([*p, total])) <= 1]
        if not usable or any(_fits(p, total) for p in readings):
            continue
        closest = min(usable, key=lambda p: _gap(_sum(p), total.value))
        added = _sum(closest)
        items.append(
            Item(
                "row-sum",
                "mismatch",
                f'{table.label}, row "{_label(row.cells)}": the columns add to {show(added)}, but the '
                f"total says {total.text}. {_arithmetic(closest, added)}",
                line=row.line,
                ref=table.label,
                rules=("RC-02",),
            )
        )


def _check_units(table: Table, mentions: list[str], items: list[Item]) -> None:
    body = [cell for row in table.rows for cell in row.cells[1:]]
    numeric = sum(parse_number(cell) is not None for cell in body)
    if numeric < 2 or numeric * 2 < len(body):
        return
    context = " ".join([table.caption, *table.header, *(_label(r.cells) for r in table.rows), *body, *mentions])
    context = _ABBREVIATION_DOTS.sub(" ", context)
    if not _UNIT.search(context) and not _UNITLESS.search(" ".join([table.caption, *table.header, *body])):
        items.append(
            Item(
                "no-unit",
                "hint",
                f"{table.label} has numbers, but no unit was found in its caption, headings or cells.",
                line=table.line,
                ref=table.label,
                rules=("RC-02",),
            )
        )
    if not any(is_total_label(_label(row.cells)) for row in table.rows):
        return
    for column in range(1, len(table.header)):
        cells = [_cell(row.cells, column) for row in table.rows]
        written = [n.unit for n in map(parse_number, cells) if n is not None and n.unit]
        if clean_cell(table.header[column]).lower() in {"unit", "units"}:
            written = [clean_cell(c) for c in cells if clean_cell(c) and not is_missing(c)]
        units = {_unit_key(unit): unit for unit in written}
        if len(units) > 1:
            items.append(
                Item(
                    "mixed-units",
                    "hint",
                    f"{table.label} has a total row, but one column mixes units "
                    f"({', '.join(sorted(units.values()))}). Check that only like units are added.",
                    line=table.line,
                    ref=table.label,
                    rules=("RC-02",),
                )
            )


def _mentions(doc: Document) -> dict[str, list[str]]:
    """Sentences that name each table: they often give its unit."""
    found: dict[str, list[str]] = {}
    for sentence in doc.sentences:
        for number in set(_TABLE_MENTION.findall(sentence.text)):
            found.setdefault(f"Table {number}", []).append(sentence.text)
    return found


def _note_unread_tables(doc: Document, notes: set[str]) -> None:
    """Say which tables the checks could not see, so that silence is never read as a pass."""
    if not doc.tables:
        notes.add("No Markdown table was found, so no sums, shares or table units were checked.")
    html = sum(line.lower().count("<table") for line in doc.lines)
    if html:
        notes.add(f"{html} table(s) written as HTML were not read.")
    read = {table.label.lower() for table in doc.tables}
    for number in range(len(doc.lines)):
        match = caption_at(doc.lines, number)
        if match and match[1].lower().startswith("tab") and f"table {match[2]}".lower() not in read:
            notes.add(f"Table {match[2]} has a caption but no Markdown table next to it, so it was not checked.")


def check_tables(doc: Document) -> tuple[list[Item], list[str]]:
    """Sums, shares and units of every table, and notes on what was left out."""
    items: list[Item] = []
    notes: set[str] = set()
    _note_unread_tables(doc, notes)
    mentions = _mentions(doc)
    for table in doc.tables:
        decimal_commas = any(is_decimal_comma(cell) for row in table.rows for cell in row.cells[1:])
        _check_columns(table, decimal_commas, items, notes)
        _check_row_totals(table, decimal_commas, items, notes)
        _check_units(table, mentions.get(table.label, []), items)
    return items, sorted(notes)
