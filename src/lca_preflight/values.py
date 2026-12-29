"""Read numbers from table cells, keeping the precision they were written with."""

from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import Decimal

_SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
_MISSING = {"", "-", "–", "—", "n/a", "na", "n.a.", "nd", "n.d.", "not applicable"}
_DECIMAL_COMMA = re.compile(r"[+-]?\d+,\d{1,2}\s?%?")
_NUMBER = re.compile(
    r"(?P<sign>[+-])?\s?"
    r"(?P<int>\d{1,3}(?:[,  ]\d{3})+|\d+)"
    r"(?P<frac>\.\d+)?"
    r"(?:\s?(?:[×x]\s?10\^?\s?(?P<exp1>[+-]?\d{1,3})|[eE](?P<exp2>[+-]?\d{1,3})))?"
    r"\s?(?P<pct>%)?"
    r"(?:\s?(?P<unit>[A-Za-zµ°][A-Za-z0-9µ°²³₂ /.·^-]{0,30}))?"
)


@dataclass(frozen=True)
class Number:
    value: Decimal
    tolerance: Decimal  # half a unit of the last digit shown
    percent: bool
    unit: str
    text: str  # as written, without emphasis and footnote marks


def clean_cell(cell: str) -> str:
    """Remove Markdown emphasis, footnote marks and odd minus signs."""
    text = re.sub(r"<sup>.{0,40}?</sup>|<br\s{0,4}/?>", " ", cell)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = text.replace("−", "-").strip()
    text = re.sub(r"(?<=10)([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "^" + m[1].translate(_SUPERSCRIPTS), text)
    text = re.sub(r"(?<=[\d%)])\s?[¹²³⁴⁵⁶⁷⁸⁹†‡§*]+$", "", text)
    text = text.strip("*_ ")
    if re.match(r"–\s?\d", text):
        text = "-" + text[1:].lstrip()
    return text


def is_missing(cell: str) -> bool:
    return clean_cell(cell).lower() in _MISSING


def is_decimal_comma(cell: str) -> bool:
    return bool(_DECIMAL_COMMA.fullmatch(clean_cell(cell)))


def parse_number(cell: str) -> Number | None:
    """The number in a cell, or None if the cell holds anything else (a range, "<0.1", words)."""
    text = clean_cell(cell)
    match = _NUMBER.fullmatch(text)
    if not match:
        return None
    digits = re.sub(r"[,  ]", "", match["int"]) + (match["frac"] or "")
    exponent = int(match["exp1"] or match["exp2"] or 0)
    value = Decimal(digits).scaleb(exponent)
    if match["sign"] == "-":
        value = -value
    last_place = exponent - (len(match["frac"]) - 1 if match["frac"] else 0)
    return Number(
        value=value,
        tolerance=Decimal(5).scaleb(last_place - 1),
        percent=bool(match["pct"]),
        unit=(match["unit"] or "").strip(),
        text=text,
    )


def show(value: Decimal) -> str:
    """A Decimal without trailing exponent notation."""
    return f"{value:f}"
