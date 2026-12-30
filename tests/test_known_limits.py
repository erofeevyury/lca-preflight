"""Failure cases we know about. Each test states what the tool does today, not what would be ideal.

If one of these starts to fail, the behaviour changed: update docs/automated_checks.md.
"""

from conftest import checks_of, report_items, study_items
from lca_preflight.values import parse_number

TOTALS = "\n## Results\n\nTable 1. In g CO2e.\n\n| Stage | A | B |\n|---|---|---|\n| Use | 2 | 5 |\n| Total | 2 | 5 |\n"


def test_missed_a_wrong_percentage_that_matches_another_number_by_chance():
    text = "## Abstract\n\nOur design cuts the impact by 60%.\n\n## Method\n\nWe sampled 60% of the sites." + TOTALS
    assert "summary-number" not in checks_of(study_items(text))  # 1 - 2/5 = 60 % too


def test_false_alarm_when_a_percentage_comes_from_rows_the_sentence_does_not_name():
    text = (
        "## Abstract\n\nMaking it causes 89% less.\n\n## Results\n\nTable 1. In g CO2e.\n\n| Stage | A | B |\n"
        "|---|---|---|\n| Material production | 3.2 | 28.0 |\n| Total | 20 | 34 |\n"
    )
    assert "summary-number" in checks_of(study_items(text))


def test_false_alarm_when_two_words_mean_the_same_basis():
    text = "The functional unit is one hot drink. Emissions per serving are low."
    assert "result-basis" in checks_of(study_items(text))


def test_missed_topic_named_only_to_say_it_was_not_done():
    text = "No sensitivity analysis was carried out."
    assert "sensitivity analysis" not in {i.ref for i in study_items(text) if i.check == "no-wording"}


def test_false_alarm_for_a_topic_described_in_other_words():
    text = "We varied each parameter by a tenth and looked at the change in the result."
    assert "sensitivity analysis" in {i.ref for i in study_items(text) if i.check == "no-wording"}


def test_missed_sums_in_tables_that_are_not_markdown():
    text = "Table 1 in kg.\n\nStage    A\nUse      1\nMake     2\nTotal    9\n"
    assert "table-sum" not in checks_of(study_items(text))


def test_missed_a_quote_that_is_real_but_does_not_support_the_finding():
    study = "The functional unit is one cup. The sky is blue."
    report = (
        "#### F-001 · GS-02 X · missing information\nMajor · high confidence · good practice\n\n"
        '- Evidence: "The sky is blue." (1)\n- Source: ILCD-PROV 6.4 III\n'
    )
    assert "quote-not-found" not in checks_of(report_items(report, study))


def test_missed_sums_in_a_table_labelled_in_another_language():
    text = "Table 1. In kg.\n\n| Stufe | A |\n|---|---|\n| Nutzung | 1 |\n| Herstellung | 2 |\n| Summe | 9 |\n"
    assert "table-sum" not in checks_of(study_items(text))


def test_a_comma_before_three_digits_is_read_as_thousands():
    assert parse_number("1,250").value == 1250


def test_a_table_numbered_with_a_letter_is_summed_but_references_to_it_are_not_matched():
    text = "See Table B.2.\n\nTable A.1. In kg.\n\n| Stage | A |\n|---|---|\n| Use | 1 |\n| Make | 2 |\n| Total | 9 |\n"
    found = checks_of(study_items(text))
    assert "table-sum" in found
    assert "missing-table-or-figure" not in found


def test_missed_a_number_written_as_words():
    text = "## Abstract\n\nOur design cuts the impact by sixty per cent." + TOTALS
    assert "summary-number" not in checks_of(study_items(text))


def test_false_alarm_when_a_parent_row_is_listed_above_its_parts():
    text = (
        "Table 1. In kg.\n\n| Stage | A |\n|---|---|\n| Make | 3 |\n| Steel | 1 |\n| Aluminium | 2 |\n| Total | 3 |\n"
    )
    assert "table-sum" in checks_of(study_items(text))


def test_missed_a_wrong_total_that_equals_the_sum_of_one_section():
    text = (
        "Table 1. In kg.\n\n| Stage | A |\n|---|---|\n| Make | 1 |\n| Ship | 2 |\n| Subtotal | 3 |\n"
        "| Use | 4 |\n| End | 1 |\n| Total | 5 |\n"  # the whole is 8
    )
    assert "table-sum" not in checks_of(study_items(text))


def test_a_caption_on_a_line_with_other_text_is_not_found():
    text = "See Table 1.\n\nand the results hold     Table 1: Inventory in kg.\n"
    assert "missing-table-or-figure" in checks_of(study_items(text))
