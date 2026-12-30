from lca_preflight.document import parse, split_row

TEXT = """# Title

## 1. Abstract

First point, e.g. this one. Second point.
<!-- hidden
note -->

**Table 1.** Results.

| Stage | A |
|---|---|
| Use \\| wash | 1 |

## Conclusions

- A bullet
- Another bullet
"""


def test_sections_tables_comments_and_sentences():
    doc = parse(TEXT)
    assert [s.text for s in doc.sentences if s.section == "Abstract"] == [
        "First point, e.g. this one.",
        "Second point.",
        "**Table 1.** Results.",  # a caption is read like any other sentence
    ]
    assert doc.comments == ((6, "hidden note"),)
    table = doc.tables[0]
    assert (table.label, table.line, table.header) == ("Table 1", 11, ("Stage", "A"))
    assert table.rows[0].cells == ("Use | wash", "1")
    assert "conclusion" in doc.section_of(18).lower()
    assert [s.text for s in doc.sentences if s.section == "Conclusions"] == ["- A bullet", "- Another bullet"]


def test_line_numbers_survive_a_removed_comment():
    doc = parse("a\n<!--\nx\n-->\nThe end.\n")
    assert [(s.line, s.text) for s in doc.sentences][-1] == (5, "The end.")


def test_plain_text_headings_and_caption_below_the_table():
    doc = parse("Abstract\n\nShort.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\nTable 4: below.\n")
    assert doc.sentences[0].section == "Abstract"
    assert doc.tables[0].label == "Table 4"


def test_split_row():
    assert split_row("| a | b \\| c |") == ("a", "b | c")


def test_abstract_in_front_matter_counts_as_abstract():
    doc = parse("---\ntitle: A study\nabstract: |\n  The cup cuts impact by 60%.\n---\n\n# Results\n\nText.\n")
    found = [(s.section, s.text) for s in doc.sentences if "60%" in s.text]
    assert found == [("Abstract", "The cup cuts impact by 60%.")]
    assert [s.section for s in doc.sentences if s.text == "Text."] == ["Results"]


def test_abstract_written_on_the_key_line_counts():
    doc = parse("---\nabstract: The cup cuts impact by 60%.\nauthor: A\n---\n\nText.\n")
    assert [s.section for s in doc.sentences if "60%" in s.text] == ["Abstract"]
    assert [s.section for s in doc.sentences if s.text == "Text."] == [""]


def test_a_rule_line_at_the_top_is_not_front_matter():
    doc = parse("---\n\n# Results\n\nText.\n")
    assert [s.section for s in doc.sentences if s.text == "Text."] == ["Results"]
