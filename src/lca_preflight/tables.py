"""Arithmetic on the study's own tables: column sums, row sums, shares and units."""

from __future__ import annotations

import re
from decimal import Decimal

from .document import CAPTION, Document, Table
from .results import Item
from .values import Number, clean_cell, is_decimal_comma, is_missing, parse_number, show

_TOTAL = re.compile(r"(?:grand |overall |net |gross )?(?:total|sum)\b", re.IGNORECASE)
_SUBTOTAL = re.compile(r"sub-?total\b", re.IGNORECASE)
_SUB_ROW = re.compile(r"(?:of which|thereof|incl\b|incl\.|including|[-–↳•] )", re.IGNORECASE)
_PARTIAL_TOTAL = re.compile(r"\b(excl\w*|without|except|only|biogenic|fossil|incl\w*)", re.IGNORECASE)
_MAX_TOTAL_ROWS = 20
_NOT_ADDITIVE = re.compile(
    r"\b(mean|average|avg|median|ratio|factor|efficiency|intensity|lifetime|year|rank|id|no\.|difference"
    r"|change|reduction|saving|increase|decrease|per unit|units?)\b",
    re.IGNORECASE,
)
_SHARE = re.compile(r"\b(share|contribution|percentage|of total|breakdown)\b", re.IGNORECASE)
_UNIT = re.compile(
    r"(?<![A-Za-z])(kg|mg|µg|g|t|tonnes?|kWh|MWh|GWh|Wh|MJ|GJ|TJ|kJ|L|l|litres?|liters?|mL|ml|m3|m³|m2|m²"
    r"|km|tkm|pkm|vkm|ha|CTUe|CTUh|Pt|mPt|kBq|DALY|CO2|CO₂|EUR|USD)(?![A-Za-z])"
)
_UNITLESS = re.compile(
    r"\b(number|count|share|score|ratio|index|dimensionless|unitless|rating|rank)\b|%", re.IGNORECASE
)
_MAX_TERMS = 12


def _label(cells: tuple[str, ...]) -> str:
    return clean_cell(cells[0]) if cells else ""


def _cell(cells: tuple[str, ...], column: int) -> str:
    return cells[column] if column < len(cells) else ""


def _arithmetic(parts: list[Number], total: Decimal) -> str:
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


def _units_of(values: list[Number]) -> set[str]:
    return {v.unit.replace("litre", "l").replace("liter", "l").replace("L", "l") for v in values if v.unit}


def _is_share_column(header: str, values: list[Number]) -> bool:
    numbers = [v for v in values if v.text != "0"]
    return "%" in header or bool(_SHARE.search(header)) or (bool(numbers) and all(v.percent for v in numbers))


def _is_heading_row(cells: tuple[str, ...]) -> bool:
    """A second heading line, such as a row of units: no row label and no number."""
    return not _label(cells) and all(parse_number(cell) is None for cell in cells[1:])


def _check_columns(table: Table, items: list[Item], notes: set[str]) -> None:
    labels = [_label(row.cells) for row in table.rows]
    totals: list[int] = []
    for index, label in enumerate(labels):
        if not _TOTAL.match(label):
            continue
        if _PARTIAL_TOTAL.search(label):
            notes.add(f'{table.label}: "{label}" was not summed, because it may cover only part of the rows.')
        elif len(totals) < _MAX_TOTAL_ROWS:
            totals.append(index)
    summary_rows = {i for i, label in enumerate(labels) if _TOTAL.match(label) or _SUBTOTAL.match(label)}
    heading_rows = {i for i, row in enumerate(table.rows) if _is_heading_row(row.cells)}
    for column in range(1, len(table.header)):
        header = clean_cell(table.header[column])
        share = "%" in header or bool(_SHARE.search(header))
        if _NOT_ADDITIVE.search(header) and not share:
            continue
        for total_row in totals:
            total_cell = _cell(table.rows[total_row].cells, column)
            total = parse_number(total_cell)
            if total is None:
                if is_decimal_comma(total_cell):
                    notes.add(f"{table.label}: decimal commas are not read, so this table was not summed.")
                continue
            plain = [i for i in range(total_row) if i not in summary_rows | heading_rows]
            earlier = [i for i in range(total_row) if i in summary_rows]
            groups = [plain]
            if earlier:
                groups.append(earlier + [i for i in plain if i > earlier[-1]])
            if any(_SUB_ROW.match(labels[i]) for i in plain):
                groups.append([i for i in plain if not _SUB_ROW.match(labels[i])])
            candidates = [_column_values(table, group, column) for group in groups]
            if candidates[0] is None:
                notes.add(f'{table.label}, column "{header}": not summed, some cells are not plain numbers.')
                continue
            parts = candidates[0]
            if len([p for p in parts if p.text != "0"]) < 2 or len(_units_of([*parts, total])) > 1:
                continue
            fits = False
            for values in candidates:
                if values is None:
                    continue
                allowed = total.tolerance + sum((v.tolerance for v in values), Decimal(0))
                fits = fits or abs(sum((v.value for v in values), Decimal(0)) - total.value) <= allowed
            row = table.rows[total_row]
            added = sum((p.value for p in parts), Decimal(0))
            if not fits:
                items.append(
                    Item(
                        "table-sum",
                        "mismatch",
                        f'{table.label}, column "{header}": the rows add to {show(added)}, but '
                        f'"{labels[total_row]}" says {total.text}. {_arithmetic(parts, added)}',
                        line=row.line,
                        ref=table.label,
                        rules=("RC-02",),
                    )
                )
        data_rows = [i for i in range(len(table.rows)) if i not in summary_rows | heading_rows]
        values = _column_values(table, data_rows, column)
        if values is not None and _is_share_column(header, values):
            _check_share(table, column, header, values, totals, items)


def _check_share(
    table: Table, column: int, header: str, values: list[Number], totals: list[int], items: list[Item]
) -> None:
    present = [v for v in values if v.text != "0"]
    if len(present) < 2:
        return
    allowed = sum((v.tolerance for v in values), Decimal(0))
    if totals:
        row = table.rows[totals[-1]]
        total = parse_number(_cell(row.cells, column))
        if total is None:
            return
        shown, value, line = total.text, total.value, row.line
        allowed += total.tolerance
        if not (_SHARE.search(header) or (all(v.percent for v in present) and 90 <= value <= 110)):
            return
    else:
        value = sum((v.value for v in values), Decimal(0))
        if not (_SHARE.search(header) and 90 <= value <= 110):
            return
        shown, line = show(value), table.line
    if abs(value - 100) > allowed:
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


def _check_row_totals(table: Table, items: list[Item]) -> None:
    last = len(table.header) - 1
    if last < 3 or not _TOTAL.match(clean_cell(table.header[last])):
        return
    columns = [c for c in range(1, last) if not _NOT_ADDITIVE.search(clean_cell(table.header[c]))]
    for row in table.rows:
        total = parse_number(_cell(row.cells, last))
        cells = [_cell(row.cells, c) for c in columns]
        if total is None or any(parse_number(c) is None and not is_missing(c) for c in cells):
            continue
        parts = [parse_number(c) or _zero() for c in cells]
        if len([p for p in parts if p.text != "0"]) < 2 or len(_units_of([*parts, total])) > 1:
            continue
        added = sum((p.value for p in parts), Decimal(0))
        allowed = total.tolerance + sum((p.tolerance for p in parts), Decimal(0))
        if abs(added - total.value) > allowed:
            items.append(
                Item(
                    "row-sum",
                    "mismatch",
                    f'{table.label}, row "{_label(row.cells)}": the columns add to {show(added)}, but the '
                    f"total says {total.text}. {_arithmetic(parts, added)}",
                    line=row.line,
                    ref=table.label,
                    rules=("RC-02",),
                )
            )


def _check_units(doc: Document, table: Table, items: list[Item]) -> None:
    body = [cell for row in table.rows for cell in row.cells[1:]]
    numeric = sum(parse_number(cell) is not None for cell in body)
    if numeric < 2 or numeric * 2 < len(body):
        return
    mentions = [s.text for s in doc.sentences if table.label in s.text]
    context = " ".join([table.caption, *table.header, *(_label(r.cells) for r in table.rows), *body, *mentions])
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
    if not any(_TOTAL.match(_label(row.cells)) for row in table.rows):
        return
    for column in range(1, len(table.header)):
        cells = [_cell(row.cells, column) for row in table.rows]
        units = _units_of([n for n in map(parse_number, cells) if n is not None])
        if clean_cell(table.header[column]).lower() in {"unit", "units"}:
            units = {clean_cell(c) for c in cells if clean_cell(c) and not is_missing(c)}
        if len(units) > 1:
            items.append(
                Item(
                    "mixed-units",
                    "hint",
                    f"{table.label} has a total row, but one column mixes units "
                    f"({', '.join(sorted(units))}). Check that only like units are added.",
                    line=table.line,
                    ref=table.label,
                    rules=("RC-02",),
                )
            )


def _note_unread_tables(doc: Document, notes: set[str]) -> None:
    """Say which tables the checks could not see, so that silence is never read as a pass."""
    if not doc.tables:
        notes.add("No Markdown table was found, so no sums, shares or table units were checked.")
    html = sum(line.lower().count("<table") for line in doc.lines)
    if html:
        notes.add(f"{html} table(s) written as HTML were not read.")
    read = {table.label.lower() for table in doc.tables}
    for line in doc.lines:
        match = CAPTION.match(line)
        if match and match[1].lower().startswith("tab") and f"table {match[2]}".lower() not in read:
            notes.add(f"Table {match[2]} has a caption but no Markdown table next to it, so it was not checked.")


def check_tables(doc: Document) -> tuple[list[Item], list[str]]:
    items: list[Item] = []
    notes: set[str] = set()
    _note_unread_tables(doc, notes)
    for table in doc.tables:
        _check_columns(table, items, notes)
        _check_row_totals(table, items)
        _check_units(doc, table, items)
    return items, sorted(notes)
