import json
import re
import shutil

import pytest
import yaml

import build
from conftest import ROOT
from lca_preflight import __version__, rules


@pytest.fixture
def copy(tmp_path, monkeypatch):
    for folder in ("rules", "schemas", "skills"):
        shutil.copytree(ROOT / folder, tmp_path / folder)
    monkeypatch.setattr(build, "ROOT", tmp_path)
    return tmp_path


def change_first_rule(folder, **changes):
    path = folder / "rules" / "inventory.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data[0].update(changes)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"default_severity": "huge"}, "'huge' is not one of"),
        ({"id": "LI-02"}, "duplicate ID"),
        ({"category": "reporting"}, "category does not match"),
        ({"surprise": 1}, "Additional properties"),
    ],
)
def test_invalid_rule_metadata_stops_the_build(copy, changes, message):
    change_first_rule(copy, **changes)
    with pytest.raises(SystemExit, match=re.escape(message)):
        build.load_rules()


def test_release_needs_checked_rules(copy):
    for path in (copy / "rules").glob("*.yaml"):
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("status: maintainer_checked", "status: source_checked"), encoding="utf-8")
    with pytest.raises(SystemExit, match="maintainer_checked"):
        build.build(True)


def test_generated_files_are_up_to_date():
    outputs, count, _ = build.build(False)
    assert count == 29
    assert [path for path, data in outputs.items() if not build.unchanged(path, data)] == []


def test_versions_and_rules_agree():
    project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert f'\nversion = "{__version__}"\n' in project
    assert build.skill_version() == __version__ == rules.load().version
    data = json.loads(rules.data_text("review_output.schema.json"))
    assert data == json.loads((ROOT / "schemas" / "review_output.schema.json").read_text(encoding="utf-8"))
