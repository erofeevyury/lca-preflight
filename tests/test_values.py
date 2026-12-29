from decimal import Decimal

import pytest

from lca_preflight.values import clean_cell, is_decimal_comma, is_missing, parse_number


@pytest.mark.parametrize(
    ("cell", "value", "tolerance"),
    [
        ("3.2", "3.2", "0.05"),
        ("-1.0", "-1.0", "0.05"),
        ("−1.0", "-1.0", "0.05"),  # minus sign
        ("–1.0", "-1.0", "0.05"),  # en dash used as minus
        ("1,234.5", "1234.5", "0.05"),
        ("12", "12", "0.5"),
        ("1.2×10⁻³", "0.0012", "0.00005"),
        ("1.2E-03", "0.0012", "0.00005"),
        ("**34.0**", "34.0", "0.05"),
        ("21.0*", "21.0", "0.05"),
        ("5¹", "5", "0.5"),
    ],
)
def test_reads_numbers_with_their_precision(cell, value, tolerance):
    number = parse_number(cell)
    assert number is not None
    assert (number.value, number.tolerance) == (Decimal(value), Decimal(tolerance))


@pytest.mark.parametrize("cell", ["<0.1", "2–5", "about 3", "3,2", "", "n/a", "A1", "1.2.3"])
def test_rejects_what_is_not_one_number(cell):
    assert parse_number(cell) is None


def test_unit_percent_and_blank_cells():
    assert parse_number("3.2 kg CO2e").unit == "kg CO2e"
    assert parse_number("38%").percent
    assert is_missing("—") and is_missing("n.a.") and not is_missing("0")
    assert is_decimal_comma("3,2") and not is_decimal_comma("1,234")
    assert clean_cell(" __Total__ ") == "Total"
