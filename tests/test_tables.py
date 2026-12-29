import pytest

from conftest import checks_of, study_items
from lca_preflight.document import parse
from lca_preflight.study import check_study

HEAD = "Table 1. Results in kg CO2e.\n\n"


def table(*rows: str, header: str = "| Stage | A |") -> str:
    columns = header.count("|") - 1
    return HEAD + "\n".join([header, "|" + "---|" * columns, *rows]) + "\n"


def mismatches(text: str) -> list:
    return [i for i in study_items(text) if i.kind == "mismatch"]


def test_wrong_column_total_is_reported_with_the_arithmetic():
    found = mismatches(table("| Make | 3.2 |", "| Wash | 16.0 |", "| Credit | -1.0 |", "| Total | 20.0 |"))
    assert [i.check for i in found] == ["table-sum"]
    assert "3.2 + 16.0 + (-1.0) = 18.2" in found[0].message


@pytest.mark.parametrize(
    "rows",
    [
        ("| Make | 1.2 |", "| Use | 2.2 |", "| Total | 3.5 |"),  # rounding of the parts
        ("| Make | 1,200 |", "| Use | 800 |", "| Total | 2,000 |"),
        ("| Make | 2 |", "| - of which steel | 1 |", "| Use | 3 |", "| Total | 5 |"),
        ("| Make | 1 |", "| Use | 2 |", "| Sub-total | 3 |", "| Credits | -1 |", "| Total | 2 |"),
        ("| Make | 1 |", "| Use | — |", "| End | 2 |", "| Total | 3 |"),
        ("| Make | 1 |", "| Use | 2 |", "| Total (excl. biogenic) | 9 |"),  # may cover only part
        ("| Make | <0.1 |", "| Use | 2 |", "| Total | 9 |"),  # not plain numbers: not summed
        ("| Make | 1 kg |", "| Use | 200 g |", "| Total | 1.2 kg |"),  # mixed units: not summed
    ],
)
def test_no_false_mismatch(rows):
    assert mismatches(table(*rows)) == []


def test_skipped_columns_and_cells_are_said_out_loud():
    from lca_preflight import document
    from lca_preflight.tables import check_tables

    text = table("| Make | 1,5 |", "| Use | 2,5 |", "| Total | 4,0 |")
    _, notes = check_tables(document.parse(text))
    assert any("decimal commas" in note for note in notes)
    text = table("| Make | <1 | ", "| Use | 2 |", "| Total | 4 |")
    _, notes = check_tables(document.parse(text))
    assert any("not plain numbers" in note for note in notes)


def test_row_totals():
    header = "| Stage | Base | Extra | Total |"
    assert mismatches(table("| Use | 1.0 | 2.0 | 3.0 |", header=header)) == []
    found = mismatches(table("| Use | 1.0 | 2.0 | 4.0 |", header=header))
    assert [i.check for i in found] == ["row-sum"]


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        (("| Use | 60 |", "| Make | 30 |", "| End | 5 |"), 1),  # 95 %
        (("| Use | 61 |", "| Make | 27 |", "| End | 11 |"), 0),  # 99 %: rounding
        (("| Use | 60 |", "| Make | 30 |", "| Total | 90 |"), 1),  # total row is not 100 %
        (("| Use | 60 |", "| Make | 40 |", "| Total | 100 |"), 0),
    ],
)
def test_shares(rows, expected):
    text = table(*rows, header="| Stage | Share (%) |")
    assert len([i for i in mismatches(text) if i.check == "share-total"]) == expected


def test_table_without_units_and_mixed_units():
    plain = "Table 1. Results.\n\n| Stage | A |\n|---|---|\n| Use | 1 |\n| Make | 2 |\n"
    assert "no-unit" in checks_of(study_items(plain))
    assert "no-unit" not in checks_of(study_items(table("| Use | 1 |", "| Make | 2 |")))
    mixed = table("| Use | 1 kg |", "| Make | 200 g |", "| Total | 1.2 kg |")
    assert "mixed-units" in checks_of(study_items(mixed))


def test_no_table_is_noted():
    from lca_preflight import document
    from lca_preflight.tables import check_tables

    assert "No Markdown table" in check_tables(document.parse("Just words."))[1][0]


def test_html_tables_are_reported_as_not_read():
    text = "Table 1. In kg.\n\n<table>\n<tr><td>Total</td><td>9</td></tr>\n</table>\n"
    notes = check_study(parse(text))[1]
    assert "1 table(s) written as HTML were not read." in notes
    assert "Table 1 has a caption but no Markdown table next to it, so it was not checked." in notes


def test_caption_without_a_readable_table_is_noted_beside_a_readable_one():
    text = (
        "Table 1. In kg.\n\n| Stage | A |\n|---|---|\n| Use | 1 |\n| Total | 1 |\n\n"
        "Some text.\n\nMore text.\n\nTable 2. In kg.\n\nStage    A\nTotal    9\n"
    )
    notes = check_study(parse(text))[1]
    assert any(note.startswith("Table 2 has a caption") for note in notes)
    assert not any(note.startswith("Table 1 has a caption") for note in notes)


def test_a_row_of_units_below_the_header_is_not_added():
    text = (
        HEAD + "| Stage | A | B |\n|---|---|---|\n| | kg | kg |\n| Use | 1 | 2 |\n| Make | 2 | 2 |\n| Total | 9 | 4 |\n"
    )
    found = [i for i in study_items(text) if i.check == "table-sum"]
    assert [i.message.split(":")[0] for i in found] == ['Table 1, column "A"']
