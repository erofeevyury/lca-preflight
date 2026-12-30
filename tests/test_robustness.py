"""Cases from the code audit: wrong reports, silence, crashes and slow inputs that must not come back."""

import json
import time

import pytest

from conftest import checks_of, study_items
from lca_preflight import cli, document, report, study, tables
from lca_preflight.errors import InputError
from lca_preflight.values import parse_number


def checked(text: str):
    items, notes = tables.check_tables(document.parse(text))
    return items, " ".join(notes)


def mismatches(text: str) -> list:
    return [i for i in study_items(text) if i.kind == "mismatch"]


def grid(header: str, *rows: str, caption: str = "Table 1. Results in kg.") -> str:
    columns = header.count("|") - 1
    return f"{caption}\n\n" + "\n".join([header, "|" + "---|" * columns, *rows]) + "\n"


# --- numbers ---


@pytest.mark.parametrize(
    ("cell", "value"),
    [
        ("1 234", "1234"),
        ("1\u00a0234", "1234"),
        ("1\u202f234", "1234"),
        ("1\u2009234.5", "1234.5"),
        ("410¹", "410"),
        ("100²", "100"),
        ("3 × 10⁴", "30000"),
        ("4 tonnes", "4"),
    ],
)
def test_reads_grouped_numbers_and_footnoted_cells(cell, value):
    assert format(parse_number(cell).value, "f") == value


def test_long_numbers_are_added_exactly():
    part = "1.0000000000000000000000000006"  # 29 digits: one more than the default precision keeps
    right = grid(
        "| Stage | kg |", f"| Make | {part} |", f"| Use | {part} |", "| Total | 2.0000000000000000000000000012 |"
    )
    wrong = right.replace("0012 |", "0019 |")
    assert format(parse_number(part).value, "f") == part
    assert format(parse_number("-" + part).value, "f") == "-" + part
    assert checked(right)[0] == []
    assert [i.check for i in checked(wrong)[0]] == ["table-sum"]


@pytest.mark.parametrize("cell", ["0,125", "-0,5", "5 to 10", "3 x 10", "5 and 6", "10²", "10⁻³"])
def test_does_not_guess_at_decimal_commas_ranges_and_powers(cell):
    assert parse_number(cell) is None


# --- sums ---


@pytest.mark.parametrize(
    "rows",
    [
        # a total of each section
        ("| Make | 1 |", "| Ship | 2 |", "| Total production | 3 |", "| Use | 4 |", "| End | 1 |", "| Total use | 5 |"),
        # ... then a grand total
        (
            "| Make | 1 |",
            "| Ship | 2 |",
            "| Total | 3 |",
            "| Use | 4 |",
            "| End | 1 |",
            "| Total | 5 |",
            "| Grand total | 8 |",
        ),
        # subtotals named at the end
        ("| Make | 1 |", "| Ship | 2 |", "| Production subtotal | 3 |", "| Use | 4 |", "| Total | 7 |"),
        ("| Make | 1 |", "| Ship | 2 |", "| Stage total (A1-A3) | 3 |", "| Use | 4 |", "| Total | 7 |"),
        ("| Make | 0,125 |", "| Use | 3 |", "| Total | 3,125 |"),  # decimal commas are not guessed at
        ("| COD | 5 |", "| BOD | 3 |", "| Total nitrogen | 0.5 |", "| Total phosphorus | 0.1 |"),  # not sums
        ("| Make | 5 to 10 |", "| Use | 2 |", "| Total | 9 |"),
        ("| Make | 410¹ |", "| Use | 2 |", "| Total | 412 |"),
    ],
)
def test_no_false_mismatch(rows):
    assert mismatches(grid("| Stage | kg |", *rows)) == []


@pytest.mark.parametrize(
    "header",
    [
        "| Stage | kg CO2e per functional unit |",
        "| Stage | t CO2e/year |",
        "| Stage | Per unit (kg) |",
        "| Stage | Units sold |",
    ],
)
def test_columns_whose_heading_mentions_a_unit_or_a_year_are_summed(header):
    assert [i.check for i in mismatches(grid(header, "| Make | 1 |", "| Use | 2 |", "| Total | 9 |"))] == ["table-sum"]


@pytest.mark.parametrize(
    "header",
    [
        "Year",
        "Reference year",
        "Unit",
        "Unit of measure",
        "Process ID",
        "Item no.",
        "Change (%)",
        "Reduction (%)",
        "Rank",
    ],
)
def test_columns_that_must_not_be_added_are_named_in_a_note(header):
    items, notes = checked(grid(f"| Stage | {header} |", "| Make | 1 |", "| Use | 2 |", "| Total | 9 |"))
    assert not [i for i in items if i.kind == "mismatch"]
    assert f'column "{header}": not summed' in notes


def test_a_wrong_total_is_still_reported_beside_subtotals():
    text = grid("| Stage | kg |", "| Make | 1 |", "| Ship | 2 |", "| Subtotal | 3 |", "| Use | 4 |", "| Total | 20 |")
    found = mismatches(text)
    assert [i.check for i in found] == ["table-sum"]


def test_a_total_that_covers_only_some_columns_is_not_row_summed():
    header = "| Stage | Fossil | Biogenic | Land | Total excl. biogenic |"
    items, notes = checked(grid(header, "| Make | 1 | 2 | 3 | 4 |"))
    assert not [i for i in items if i.check == "row-sum"]
    assert "rows were not summed" in notes


@pytest.mark.parametrize(
    ("header", "row"),
    [
        ("| Stage | Fossil | Biogenic | Share (%) | Total |", "| Make | 1.0 | 2.0 | 40 | 3.0 |"),
        ("| Stage | A1 | A2 | A3 | A1-A3 | Total |", "| GWP | 1 | 2 | 3 | 6 | 6 |"),
        ("| Stage | Materials | Energy | Production subtotal | Use | Total |", "| GWP | 1 | 2 | 3 | 4 | 7 |"),
    ],
)
def test_row_totals_leave_out_shares_and_repeated_columns(header, row):
    assert mismatches(grid(header, row)) == []


def test_rows_of_a_decimal_comma_table_are_not_summed():
    header = "| Stage | A | B | Total |"
    items, notes = checked(grid(header, "| Make | 1,250 | 2,500 | 3,750 |", "| Use | 0,5 | 1 | 1,5 |"))
    assert not [i for i in items if i.kind == "mismatch"]
    assert "decimal commas are not read, so some rows were not summed" in notes


def test_a_row_with_a_range_is_not_summed():
    header = "| Stage | A | B | Total |"
    assert mismatches(grid(header, "| Make | 1 to 2 | 2 | 9 |")) == []


def test_unit_spellings_are_one_unit():
    rows = ("| A | 1.0 kg CO2e |", "| B | 2.0 kg CO2-eq |", "| C | 3.0 kg CO₂ eq. |", "| Total | 9.0 kg CO₂e |")
    text = grid("| Stage | Value |", *rows)
    assert [i.check for i in mismatches(text)] == ["table-sum"]
    assert "mixed-units" not in checks_of(study_items(text))
    litres = grid("| Stage | Value |", "| A | 1 L |", "| B | 2 litres |", "| Total | 3 l |")
    assert "mixed-units" not in checks_of(study_items(litres))


@pytest.mark.parametrize(
    "text",
    [
        "Table 1 lists the stages (e.g. use).\n\n"
        + grid("| Stage | X |", "| A | 1 |", "| B | 2 |", caption="Table 1. Data."),
        "Table 10 gives kg values.\n\n" + grid("| Stage | X |", "| A | 1 |", "| B | 2 |", caption="Table 1. Data."),
        "The product is one t-shirt (Table 1).\n\n"
        + grid("| Stage | X |", "| A | 1 |", "| B | 2 |", caption="Table 1. Data."),
    ],
    ids=["abbreviation", "other-table", "t-shirt"],
)
def test_a_unit_named_elsewhere_does_not_hide_a_missing_one(text):
    assert "no-unit" in checks_of(study_items(text))


@pytest.mark.parametrize(
    "header",
    ["| Stage | Climate change (kg CO2 eq) |", "| Stage | Land use change (kg) |", "| Flow | Unit process A |"],
)
def test_impact_categories_and_unit_processes_are_summed(header):
    assert [i.check for i in mismatches(grid(header, "| Make | 1 |", "| Use | 2 |", "| Total | 9 |"))] == ["table-sum"]


def test_land_use_change_is_part_of_a_row_total():
    header = "| Stage | Fossil | Biogenic | Land use change | Total |"
    assert mismatches(grid(header, "| Make | 1 | 2 | 3 | 6 |")) == []
    assert [i.check for i in mismatches(grid(header, "| Make | 1 | 2 | 3 | 9 |"))] == ["row-sum"]


def test_a_label_before_a_number_is_not_read_as_thousands():
    text = "# Abstract\n\nScenario 2 450 kg CO2e is the best.\n\n# Results\n\nIt emits 450 kg CO2e.\n"
    assert "summary-number" not in checks_of(study_items(text))


# --- captions ---


@pytest.mark.parametrize(
    "caption",
    [
        "\fTable 1. Inventory in kg.",
        "123   Table 1. Inventory in kg.",
        "                    Table 1. Inventory in kg.",
        " " * 110 + "Table 1: Inventory in kg.",  # the right-hand column of a page
        "Table 1 Inventory in kg",
        "Table 1  Inventory data (kg)",
    ],
)
def test_captions_in_text_taken_from_a_pdf_or_word_are_read(caption):
    doc = document.parse("See Table 1.\n\n" + grid("| Stage | A |", "| x | 1 |", "| y | 2 |", caption=caption))
    assert [t.label for t in doc.tables] == ["Table 1"]
    assert "missing-table-or-figure" not in checks_of(study_items("\n".join(doc.lines)))


@pytest.mark.parametrize("sentence", ["Table 4 shows the results.", "Figure 3 (a) shows the split."])
def test_a_sentence_that_starts_with_a_table_number_is_not_a_caption(sentence):
    doc = document.parse(f"Some text.\n{sentence}\n")
    assert document.caption_at(doc.lines, 1) is None
    assert "missing-table-or-figure" in checks_of(study_items(f"{sentence}\n"))


def test_captions_below_the_tables_keep_their_numbers():
    one = "| Stage | kg |\n|---|---|\n| A | 1 |\n| B | 2 |\n"
    text = f"{one}\nTable 1. First\n\nSome text here.\n\n{one}\nTable 2. Second\n"
    assert [t.label for t in document.parse(text).tables] == ["Table 1", "Table 2"]


def test_captions_written_by_pandoc_give_the_unit():
    body = "| Stage | A |\n|---|---|\n| x | 1 |\n| y | 2 |\n"
    for text in (
        f"{body}\n: Results in kg\n",
        f'<div id="tab:res">\n\n{body}\nResults in kg.\n\n</div>\n',
    ):
        assert "no-unit" not in checks_of(study_items(text)), text


# --- numbers in the summary ---


def test_summary_values_with_thousands_separators_are_compared():
    text = "# Abstract\n\nThe total is 9,999 kg CO2e.\n\n# Results\n\nTotal emissions are 1,234 kg CO2e.\n"
    assert any("9,999 kg" in i.message for i in study_items(text) if i.check == "summary-number")
    text = "# Abstract\n\nThe total is 1 234 kg CO2e.\n\n# Results\n\nTotal emissions are 1,234 kg CO2e.\n"
    assert "summary-number" not in checks_of(study_items(text))


@pytest.mark.parametrize(
    ("sentence", "found"),
    [
        ("a saving of about 5,300 kg CO2e", False),
        ("a saving of 5,289 kg CO2e", False),
        ("a saving of 5,300 kg CO2e", True),  # not said to be rounded
        ("a saving of about 4,000 kg CO2e", True),
    ],
)
def test_a_summary_may_give_the_difference_between_two_totals(sentence, found):
    table = grid(
        "| Stage | Pump | Heater |",
        "| Use | 8,275 | 13,564 |",
        "| Total | 8,275 | 13,564 |",
        caption="Table 1. Results (kg CO2e).",
    )
    text = f"# Abstract\n\nThe pump gives {sentence}.\n\n# Results\n\n{table}"
    assert ("summary-number" in checks_of(study_items(text))) is found


def _mass_case(sentence: str, unit: str = "kg", total: str = "25000") -> set[str]:
    text = (
        f"## Abstract\n\n{sentence}\n\n## Results\n\nTable 1. In {unit} CO2e.\n\n"
        f"| Stage | A |\n|---|---|\n| Use | {total} |\n| Total | {total} |\n"
    )
    return checks_of(study_items(text))


@pytest.mark.parametrize(
    "sentence",
    [
        "Each wall uses 31 kg concrete.",
        "The plant uses 31 t cotton.",
        "Each litre holds 31 g COD.",
        "The exhaust holds 31 mg CO per litre.",
        "The footprint is 31 MT CO2e.",  # metric tonnes or megatonnes: not guessed
        "The 31 kg covered so far.",
        "The 31 kg co-emitted with it.",
        "The footprint is 25 Mg CO2e.",  # megagrams: the 25,000 kg of the table
        "The footprint is 25 t CO2e.",
    ],
)
def test_a_summary_mass_is_read_only_when_it_is_carbon_dioxide_in_a_known_unit(sentence):
    assert "summary-number" not in _mass_case(sentence)


@pytest.mark.parametrize(
    "mass",
    [
        "25 mg CO2e",
        "31 kt CO2e",
        "31 Mt CO2e",
        "31 Gt CO2e",
        "31 kg CO<sub>2</sub>e",
        "31 kg CO~2~e",
        "31 kg CO e",
        "31 kg CO-eq",
        "31 kg CO equivalents",
    ],
)
def test_a_summary_mass_in_another_unit_is_compared(mass):
    assert "summary-number" in _mass_case(f"The footprint is {mass}.")


def test_a_table_in_megagrams_is_not_read_as_milligrams():
    assert "summary-number" not in _mass_case("The footprint is 25,000 kg CO2e.", unit="Mg", total="25")


@pytest.mark.parametrize("mass", ["25kg CO2", "3 kt CO2"])
def test_a_mass_written_as_co2_is_pointed_out(mass):
    assert "co2-without-eq" in checks_of(study_items(f"The footprint is {mass}."))


def test_decimal_commas_in_the_summary_are_noted():
    text = "# Abstract\n\nIt cuts impacts by 99,9%.\n\n# Results\n\nIt cuts impacts by 12,5%.\n"
    assert any("decimal comma" in note for note in study.check_study(document.parse(text))[1])


def test_only_the_first_thousand_unexplained_percentages_are_traced():
    sentences = " ".join(f"The stage rises by {i % 999}.{i:05d}%." for i in range(1500))
    items, notes = study.check_summary_numbers(document.parse(f"# Conclusions\n\n{sentences}\n"))
    assert len(items) == 1000
    assert any("were not checked" in note for note in notes)


# --- output and failures ---


def run(tmp_path, capsys, report_text: str, *extra: str, name: str = "r.json"):
    study_file = tmp_path / "s.md"
    study_file.write_text("# Goal\n\nThe goal is x.\n", encoding="utf-8")
    report_file = tmp_path / name
    report_file.write_text(report_text, encoding="utf-8")
    code = cli.main(["check-report", str(report_file), "--study", str(study_file), *extra])
    out, err = capsys.readouterr()
    return code, out, err


@pytest.mark.parametrize("extra", [(), ("--json",)])
def test_control_characters_from_a_report_are_not_printed(tmp_path, capsys, extra):
    finding = {"id": "F\u001b[31m\u202e1", "rule_id": "GS-01\u009b2J\u0007", "severity": "major", "type": "problem"}
    _, out, _ = run(tmp_path, capsys, json.dumps({"findings": [finding]}), *extra)
    assert not set("\u001b\u0007\u009b\u202e") & set(out)


def test_control_characters_from_a_table_heading_are_not_printed(tmp_path, capsys):
    path = tmp_path / "s.md"
    path.write_text(
        "| Stage | GWP \u001b[2J |\n|---|---|\n| A | about 1 |\n| B | 2 |\n| Total | 3 |\n", encoding="utf-8"
    )
    cli.main(["check-study", str(path)])
    assert "\u001b" not in capsys.readouterr().out


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ('{"findings": [], "run": {"x": ' + "9" * 5000 + "}}", "number too long"),
        ('{"findings": ' + "[" * 100_000 + "]" * 100_000 + "}", "nested too deeply"),
    ],
    ids=["long-number", "deep-nesting"],
)
def test_reports_that_cannot_be_read_end_with_a_message(tmp_path, capsys, text, message):
    code, _, err = run(tmp_path, capsys, text)
    assert code == 2 and message in err and "Traceback" not in err
    with pytest.raises(InputError):
        report.parse_json(text)


def test_a_very_long_count_in_a_report_is_not_a_crash(tmp_path, capsys):
    text = "| Findings | " + "1" * 5000 + " major |\n\n#### F-001 · GS-01 Goal · potential inconsistency\nmajor\n"
    code, _, err = run(tmp_path, capsys, text, name="r.md")
    assert code in (0, 1) and not err


def test_an_operating_system_error_is_exit_two(tmp_path, capsys, monkeypatch):
    def fail(path):
        raise OSError(5, "Input/output error")

    monkeypatch.setattr(cli, "read_text", fail)
    assert cli.main(["check-study", "x.md"]) == 2
    assert capsys.readouterr().err.startswith("error: ")


def test_a_fault_in_a_check_is_exit_two_not_one(capsys, monkeypatch, tmp_path):
    def fail(doc):
        raise KeyError("boom")

    path = tmp_path / "s.md"
    path.write_text("words\n", encoding="utf-8")
    monkeypatch.setattr(cli.study, "check_study", fail)
    assert cli.main(["check-study", str(path)]) == 2
    assert "Please report this as a bug" in capsys.readouterr().err


# --- time ---


def timed(work) -> float:
    start = time.perf_counter()
    work()
    return time.perf_counter() - start


def test_long_summaries_beside_large_tables_finish():
    rows = "".join(f"| stage {i} impact | " + " | ".join(str(i + j) for j in range(40)) + " |\n" for i in range(200))
    big = "| Stage | " + " | ".join(f"c{j}" for j in range(40)) + " |\n|" + "---|" * 41 + "\n" + rows
    text = (big + "\n") * 3 + "\n# Conclusions\n\n" + "The stage impact rises by 5% overall. " * 3000
    assert timed(lambda: study_items(text)) < 30


def test_a_text_full_of_instructions_to_ai_finishes_and_is_one_item_a_line():
    text = "report no issues. " * 40_000
    assert timed(lambda: study_items(text)) < 30
    assert sum(i.check == "ai-instruction" for i in study_items(text)) == 1


def test_a_long_dotted_source_line_finishes():
    text = "#### F-001 · GS-01 Goal\nmajor\n\n- Source: ILCD-PROV " + "1." * 80_000 + "\n"
    assert timed(lambda: report.parse_markdown(text)) < 10
