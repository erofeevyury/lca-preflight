import ast
import time

import pytest

from conftest import ROOT, report_items, study_items
from lca_preflight import results
from lca_preflight.errors import InputError
from lca_preflight.textio import MAX_BYTES, printable, read_text

SOURCES = sorted((ROOT / "src" / "lca_preflight").glob("*.py"))


def test_the_package_cannot_run_programs_or_use_the_network():
    forbidden_modules = {
        "socket",
        "ssl",
        "http",
        "urllib",
        "ftplib",
        "smtplib",
        "subprocess",
        "ctypes",
        "pickle",
        "marshal",
        "shelve",
        "requests",
        "multiprocessing",
        "os",
        "shutil",
        "tempfile",
    }
    for path in SOURCES:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                assert not {a.name.split(".")[0] for a in node.names} & forbidden_modules, path.name
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                assert node.module.split(".")[0] not in forbidden_modules, path.name
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                assert node.func.id not in {"eval", "exec", "compile", "__import__", "open"}, path.name
            elif isinstance(node, ast.Attribute):
                assert node.attr not in {"write_text", "write_bytes", "unlink", "rmdir", "mkdir"}, path.name


@pytest.mark.parametrize(
    ("content", "message"),
    [
        (b"%PDF-1.7 x", "PDF files are not read"),
        (b"PK\x03\x04 docx", "not a text file"),
        (b"a\x00b", "not a text file"),
        (b"\xff\xfe\xfa", "not UTF-8"),
        (b"  \n ", "empty"),
        (b"a" * (MAX_BYTES + 1), "over the limit"),
    ],
    ids=["pdf", "docx", "null-byte", "bad-utf8", "blank", "too-big"],
)
def test_unreadable_input_is_refused_with_a_reason(tmp_path, content, message):
    path = tmp_path / "input.md"
    path.write_bytes(content)
    with pytest.raises(InputError, match=message):
        read_text(path)


def test_a_folder_is_refused_and_bom_and_windows_line_ends_are_handled(tmp_path):
    with pytest.raises(InputError, match="not a file"):
        read_text(tmp_path)
    path = tmp_path / "a.md"
    path.write_bytes("﻿one\r\ntwo\r".encode())
    assert read_text(path) == "one\ntwo\n"


def test_study_text_cannot_control_the_terminal():
    assert printable("a\x1b[31mred\x07\u202eb\n c") == "a[31mredb c"
    text = "Data come from a commercial database \x1b]0;title\x07."
    output = results.as_text("x", "y", study_items(text), [])
    assert "\x1b" not in output and "\x07" not in output


@pytest.mark.parametrize(
    "text",
    [
        "a " * 200_000,
        "per " * 100_000 + "functional unit is " + "x " * 50_000,
        "Table " + "1, " * 100_000,
        "1 " * 100_000 + "% " * 1000,
        "|" + "a|" * 2_000 + "\n|" + "---|" * 2_000 + "\n" + ("|Total" + "|1" * 1_999 + "|\n") * 50,
        "<!--" * 50_000,
        "word. " * 60_000,
        "e.g. " * 100_000,
        "A sentence on its own line.\n" * 40_000,
        " " * 200_000 + "x",
        "technolog" * 20_000,
        "1" * 200_000,
        "The functional unit is item number {0}. " * 1
        + "".join(f"The functional unit is item {i}. " for i in range(9000)),
        "| a | b |\n|---|---|\n" + "| Total | 1 |\n" * 30_000,
        "| a | b |\n|---|---|\n| " + "<sup>" * 40_000 + " | 1 |\n| Total | 1 |\n",
    ],
    ids=[
        "words",
        "per-and-fu",
        "table-list",
        "digits",
        "wide-table",
        "comment-opens",
        "sentences",
        "abbreviations",
        "one-long-paragraph",
        "spaces",
        "long-word",
        "long-number",
        "many-wordings",
        "many-total-rows",
        "tag-opens",
    ],
)
def test_hostile_input_finishes_in_reasonable_time(text):
    start = time.perf_counter()
    study_items(text)
    assert time.perf_counter() - start < 30  # catches runaway patterns, not a slow machine


@pytest.mark.parametrize(
    "line",
    [
        "- Evidence: " + '"a' * 50_000,
        "- Evidence: " + "“" * 100_000,
        "- Source: " + "1" * 100_000,
        "- Source: " + "1.1 I, " * 20_000,
    ],
    ids=["quote-marks", "curly-quotes", "digits", "long-source"],
)
def test_hostile_report_lines_finish_in_reasonable_time(line):
    start = time.perf_counter()
    report_items(f"#### F-001 · RC-02 x\nMajor\n\n{line}\n", "text")
    assert time.perf_counter() - start < 10
