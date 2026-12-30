"""Read numbers from table cells, keeping the precision they were written with."""

from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import MAX_EMAX, MAX_PREC, MIN_EMIN, Context, Decimal

# The default context rounds to 28 digits, which can make a correct total of longer numbers look wrong.
# Use it for scaling, adding and subtracting only: a division here would not fit in memory.
EXACT = Context(prec=MAX_PREC, Emax=MAX_EMAX, Emin=MIN_EMIN)
_SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
_MISSING = {"", "-", "–", "—", "n/a", "na", "n.a.", "nd", "n.d.", "not applicable"}
# "0,125" can only be a decimal comma: no group of thousands starts with a lone zero.
_DECIMAL_COMMA = re.compile(r"[+-]?(?:\d+,\d{1,2}|0,\d+)\s?%?")
_ZERO_COMMA = re.compile(r"[+-]?\s?0,\d")
# A unit that starts like this belongs to a range or a product: "5 to 10", "3 x 10".
_NOT_A_UNIT = re.compile(r"(?:x|to|and|or|vs)(?![A-Za-z])")
# Comma, space, no-break space, narrow no-break space and thin space.
_THOUSANDS = ",\u0020\u00a0\u202f\u2009"
_NUMBER = re.compile(
    r"(?P<sign>[+-])?\s?"
    rf"(?P<int>\d{{1,3}}(?:[{_THOUSANDS}]\d{{3}})+|\d+)"
    r"(?P<frac>\.\d+)?"
    r"(?:\s?(?:[×x]\s?10\^?\s?(?P<exp1>[+-]?\d{1,3})|[eE](?P<exp2>[+-]?\d{1,3})))?"
    r"\s?(?P<pct>%)?"
    r"(?:\s?(?P<unit>[A-Za-zµ°][A-Za-z0-9µ°²³₂ /.·^-]{0,30}))?"
)


@dataclass(frozen=True)
class Number:
    """A number read from a table cell, with how precisely it was written."""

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
    # A superscript is a power of ten after "×", or on a bare "10". In "410¹" it is a footnote mark.
    text = re.sub(
        r"([×x]\s?10|^[+-]?10)([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: f"{m[1]}^{m[2].translate(_SUPERSCRIPTS)}", text
    )
    text = re.sub(r"(?<=[\d%)])\s?[¹²³⁴⁵⁶⁷⁸⁹†‡§*]+$", "", text)
    text = text.strip("*_ ")
    if re.match(r"–\s?\d", text):
        text = "-" + text[1:].lstrip()
    return text


def is_missing(cell: str) -> bool:
    """True for a cell that says there is no value: blank, a dash, "n/a" or "nd"."""
    return clean_cell(cell).lower() in _MISSING


def is_decimal_comma(cell: str) -> bool:
    """True for a number written with a decimal comma, such as "0,125"."""
    return bool(_DECIMAL_COMMA.fullmatch(clean_cell(cell)))


def parse_number(cell: str) -> Number | None:
    """The number in a cell, or None if the cell holds anything else (a range, "<0.1", words)."""
    text = clean_cell(cell)
    match = _NUMBER.fullmatch(text)
    if not match or _ZERO_COMMA.match(text) or _NOT_A_UNIT.match(match["unit"] or ""):
        return None
    digits = re.sub(f"[{_THOUSANDS}]", "", match["int"]) + (match["frac"] or "")
    exponent = int(match["exp1"] or match["exp2"] or 0)
    value = EXACT.scaleb(Decimal(digits), exponent)
    if match["sign"] == "-":
        value = value.copy_negate()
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
