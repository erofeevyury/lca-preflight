import json
import re
import shutil

import pytest
import yaml

import build
from conftest import ROOT
from lca_preflight import __version__, report, rules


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
    assert count == 32
    assert [path for path, data in outputs.items() if not build.unchanged(path, data)] == []


def test_the_checker_knows_every_category_name():
    assert [name.lower().split(" and consistency")[0] for name in build.CATEGORIES.values()] == list(
        report.CATEGORY_NAMES
    )


def test_versions_and_rules_agree():
    project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert f'\nversion = "{__version__}"\n' in project
    assert build.skill_version() == __version__ == rules.load().version
    data = json.loads(rules.data_text("review_output.schema.json"))
    assert data == json.loads((ROOT / "schemas" / "review_output.schema.json").read_text(encoding="utf-8"))


def schema_values(node):
    """Every string the schema fixes, as an enum member or a constant."""
    if isinstance(node, dict):
        for value in node.get("enum", []):
            if isinstance(value, str):
                yield value
        if isinstance(node.get("const"), str):
            yield node["const"]
        for child in node.values():
            yield from schema_values(child)
    elif isinstance(node, list):
        for child in node:
            yield from schema_values(child)


def test_instructions_name_every_value_the_schema_allows():
    schema = json.loads((ROOT / "schemas" / "review_output.schema.json").read_text(encoding="utf-8"))
    skill = ROOT / "skills" / "lca-preflight"
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    text += (skill / "references" / "report_format.md").read_text(encoding="utf-8")
    authors_only = {"accepted", "rejected", "unsure"}  # author_decision: written by the author, not the assistant
    missing = [v for v in set(schema_values(schema)) - authors_only if f"`{v}`" not in text and f'"{v}"' not in text]
    assert sorted(missing) == []
