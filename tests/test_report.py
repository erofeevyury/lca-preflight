import json

import pytest

from lca_preflight import report
from lca_preflight.errors import InputError


def test_both_forms_of_the_example_read_the_same(example_report_md, example_report_json):
    md = {f.id: f for f in report.parse("r.md", example_report_md).findings}
    js = {f.id: f for f in report.parse("r.json", example_report_json).findings}
    assert md.keys() == js.keys()
    assert len(md) == 24
    for key, finding in js.items():
        other = md[key]
        for name in ("rule_id", "related", "type", "severity", "sources", "needs_judgement"):
            assert getattr(finding, name) == getattr(other, name), (key, name)
        if finding.type != "cannot_assess":  # the Markdown form lists these without quotes
            assert finding.quotes == other.quotes, key


def test_counts_skipped_and_nothing_found(example_report_md):
    parsed = report.parse("r.md", example_report_md)
    assert parsed.counts == {"major": 11, "moderate": 7, "minor": 3, "note": 1, "cannot_assess": 2}
    assert parsed.skipped == ["IA-03", "LI-08", "RC-05", "SB-04"]
    assert parsed.nothing_found == ["IA-04", "IN-01", "LI-03"]
    assert parsed.ruleset_version == "0.1.0"
    assert parsed.has_limits and parsed.has_ai_statement and not parsed.problems


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("ILCD-PROV 6.4 III, IV and IX", ["6.4 III", "6.4 IV", "6.4 IX"]),
        ("7.10 I; 10.2 I", ["7.10 I", "10.2 I"]),
        ("ILCD-PROV 9.2 I; LAURENT-2020 section 4.4.1", ["9.2 I", "section 4.4.1"]),
        ("ILCD-PROV 6.5.4 I (SHALL)", ["6.5.4 I"]),
    ],
)
def test_parse_sources(text, expected):
    assert [place for _, place in report.parse_sources(text)] == expected


def test_quotes_with_inner_quote_marks_and_code_spans():
    text = (
        "#### F-001 · RC-02 X · calculation error\nMajor · high confidence · good practice\n\n"
        '- Evidence: "the so-called "green" cup" (Abstract); "second" (Results)\n'
        "- Evidence (rows): `| a | 1 |`\n"
    )
    assert report.parse("r.md", text).findings[0].quotes == ('the so-called "green" cup', "second", "| a | 1 |")


@pytest.mark.parametrize("text", ["Hello.", "{}", "{not json", "[]", "## Findings\n\nNone."])
def test_refuses_what_is_not_a_report(text):
    with pytest.raises(InputError):
        report.parse("x.md" if not text.startswith(("{", "[")) else "x.json", text)


def test_json_that_breaks_the_schema_is_reported_not_crashed():
    broken = {
        "findings": [{"id": 5, "evidence": "x", "source": "y", "related_rules": 3}, "nonsense"],
        "rules_skipped": "no",
        "warnings": [1],
    }
    parsed = report.parse("r.json", json.dumps(broken))
    assert any(i.check == "schema" for i in parsed.problems)
    assert parsed.findings[0].id == "5"


# Variations that real assistants produced in the Stage 6 benchmark. Each was
# misread before it was fixed.


def _only(text):
    parsed = report.parse("r.md", text)
    assert len(parsed.findings) == 1
    return parsed.findings[0]


@pytest.mark.parametrize(
    ("meta", "severity"),
    [
        ("Major (raised from moderate: half of the result) · high confidence · good practice", "major"),
        ("Note (as for every unassessed item), but **potentially major** · high confidence", "note"),
        ("**Gas in MJ is multiplied by a factor per kWh**\nMajor · high confidence · good practice", "major"),
        ("**Minor slip with a large effect**\nMajor · high confidence · good practice", "major"),
    ],
)
def test_severity_with_an_explanation_or_a_title_line(meta, severity):
    finding = _only(f"#### F-001 · RC-02 X · calculation error\n{meta}\n- Looked in: all\n")
    assert (finding.severity, finding.confidence) == (severity, "high")


@pytest.mark.parametrize(
    ("evidence", "expected"),
    [
        ('"first part" (§3) and "second part" (§4)', ("first part", "second part")),
        ('"first part" and "second part"', ("first part", "second part")),
        ('"first part" listed as key (§4); "second part"', ("first part", "second part")),
        ('"the so-called "green" cup" (Abstract)', ('the so-called "green" cup',)),
        ('"| a | 1 |" against “curly words” and `a code span`', ("| a | 1 |", "curly words", "a code span")),
        ('the word "green" is used', ("green",)),
        ("no quote at all", ()),
    ],
)
def test_quoted_passages(evidence, expected):
    assert report.quoted(evidence) == expected


def test_evidence_given_as_sub_bullets():
    finding = _only(
        "#### F-001 · RC-02 X · calculation error\nMajor · high confidence · good practice\n\n"
        "- Evidence:\n"
        '  - "first part" (§3)\n'
        '  - "| a | 1 |" (Table 1)\n'
        "- Why it matters:\n"
        '  - "not evidence" is only mentioned here.\n'
        "- Source: ILCD-PROV 7.10 I\n"
    )
    assert finding.quotes == ("first part", "| a | 1 |")
    assert finding.sources == (("ILCD-PROV", "7.10 I"),)


def test_unassessed_items_as_a_table_or_with_related_rules_in_the_heading():
    parsed = report.parse(
        "r.md",
        "#### F-001 · LI-03 Missing data · cannot assess (related: IA-02)\n- Looked in: all\n\n"
        "## Could not be assessed\n\n| No. | Rule | Missing |\n|---|---|---|\n| F-002 | RC-04 | files |\n",
    )
    assert [(f.id, f.rule_id, f.type, f.severity) for f in parsed.findings] == [
        ("F-001", "LI-03", "cannot_assess", "note"),
        ("F-002", "RC-04", "cannot_assess", "note"),
    ]
    assert parsed.findings[0].related == ("IA-02",)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("ILCD-PROV 8.2 III (nearest listed; it concerns sums)", ["8.2 III"]),
        ("none of the provisions listed for this rule concerns prices.", []),
    ],
)
def test_parse_sources_with_asides_and_none(text, expected):
    assert [place for _, place in report.parse_sources(text)] == expected


@pytest.mark.parametrize(
    "row",
    [
        "9 major, 8 moderate, 5 minor, 1 note; 3 items could not be assessed",
        "Major 9, Moderate 8, Minor 5, Notes 1. Could not be assessed: 3",
        "Major 9 · Moderate 8 · Minor 5 · Notes 1 · Could not be assessed 3",
        "9 major, 8 moderate, 5 minor, 1 note; plus 3 that could not be assessed",
    ],
)
def test_counts_in_either_order(row):
    parsed = report.parse("r.md", f"| Findings | {row} |\n\n## Skipped\n\n- IA-03: none\n")
    assert parsed.counts == {"major": 9, "moderate": 8, "minor": 5, "note": 1, "cannot_assess": 3}


def test_a_headed_cannot_assess_item_needs_no_quote_and_is_a_note():
    finding = _only("#### F-009 · RC-02 · cannot assess (Note)\n- Provide: the calculation.\n- Source: rule RC-02\n")
    assert (finding.type, finding.severity, finding.looked_in, finding.sources) == ("cannot_assess", "note", True, ())


def test_unassessed_items_as_bold_lines_and_a_section_that_says_none():
    parsed = report.parse(
        "r.md",
        "## Could not be assessed\n\n**F-002 · RC-02 Numbers agree** (note; related: IA-02)\n- Missing: files.\n\n"
        "## Skipped\n\nNone. GS-03 was applied because section 6 compares.\n",
    )
    assert [(f.id, f.rule_id, f.related) for f in parsed.findings] == [("F-002", "RC-02", ("IA-02",))]
    assert parsed.skipped == []


def test_rules_listed_under_a_category_name_are_counted():
    text = """# LCA Preflight report

## Nothing found

- Goal and scope: GS-01, GS-02
- **Inventory:** LI-04
Reporting and consistency: RC-02

Nothing found does not mean correct.

## Skipped

- GS-05: not public, see GS-03 for the comparison itself
- SB-04, IA-03: no offsets and no weighting
"""
    parsed = report.parse("r.md", text)
    assert parsed.nothing_found == ["GS-01", "GS-02", "LI-04", "RC-02"]
    assert parsed.skipped == ["GS-05", "SB-04", "IA-03"]


@pytest.mark.parametrize(
    "rows",
    [
        "| Findings | 4 major, 1 moderate, 0 minor, 0 notes; 13 could not be assessed |",
        "| Findings | Major 4, moderate 1, minor 0, notes 0 |\n| Could not be assessed | 13 |",
    ],
)
def test_the_unassessed_count_is_read_from_the_same_row_or_its_own(rows):
    parsed = report.parse("r.md", f"{rows}\n\n## Skipped\n\n- GS-05: not public\n")
    assert parsed.counts == {"major": 4, "moderate": 1, "minor": 0, "note": 0, "cannot_assess": 13}


@pytest.mark.parametrize("line", ["## Draft AI-use statement", "**Draft AI-use statement**, to adapt:"])
def test_an_ai_use_statement_is_found_as_a_heading_or_a_bold_line(line):
    parsed = report.parse("r.md", f"## Skipped\n\n- GS-05: not public\n\n{line}\n\n> We used it.\n")
    assert parsed.has_ai_statement
