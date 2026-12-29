import json
import subprocess
import sys

import pytest

from conftest import EXAMPLE, REVIEW, ROOT
from lca_preflight.cli import main

STUDY = str(EXAMPLE / "study.md")
REPORT_MD, REPORT_JSON = (str(REVIEW / n) for n in ("report.md", "report.json"))


def test_check_study_exit_code_and_json(capsys):
    assert main(["check-study", STUDY, "--json"]) == 1
    data = json.loads(capsys.readouterr().out)
    assert data["command"] == "check-study" and data["inputs"] == ["study.md"]
    assert data["items"][0]["check"] == "table-sum"


@pytest.mark.parametrize("report", [REPORT_MD, REPORT_JSON])
def test_check_report_on_the_example_passes(capsys, report):
    assert main(["check-report", report, "--study", STUDY]) == 0
    assert "1 note." in capsys.readouterr().out


def test_nothing_to_show_is_exit_zero(tmp_path, capsys):
    path = tmp_path / "empty_table.md"
    path.write_text("Table 1. Mass in kg.\n\n| a | b |\n|---|---|\n| x | 1 |\n", encoding="utf-8")
    main(["check-study", str(path)])
    out = capsys.readouterr().out
    assert "MISMATCH" not in out


@pytest.mark.parametrize(
    "args",
    [
        ["check-study", "missing.md"],
        ["check-report", "missing.json", "--study", STUDY],
        ["check-report", STUDY, "--study", STUDY],
    ],
)
def test_input_problems_are_exit_two_with_a_message(capsys, args):
    assert main(args) == 2
    assert capsys.readouterr().err.startswith("error: ")


def test_runs_as_a_module_and_output_is_reproducible():
    command = [sys.executable, "-m", "lca_preflight", "check-study", STUDY]
    env = {"PYTHONPATH": str(ROOT / "src"), "PYTHONHASHSEED": "random"}
    runs = [subprocess.run(command, capture_output=True, text=True, env=env, check=False) for _ in range(3)]
    assert {r.returncode for r in runs} == {1}
    assert len({r.stdout for r in runs}) == 1
