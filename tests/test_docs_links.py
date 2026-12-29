"""Relative links in the Markdown documents must point at files that exist."""

import re

import pytest

from conftest import ROOT

LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")
SKIPPED = {".pytest_cache", ".venv", "venv", "node_modules", "benchmarks"}


def documents():
    for path in sorted(ROOT.rglob("*.md")):
        if not SKIPPED.intersection(path.relative_to(ROOT).parts):
            yield path


@pytest.mark.parametrize("path", list(documents()), ids=lambda p: str(p.relative_to(ROOT)))
def test_relative_links_resolve(path):
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    missing = [link for link in LINK.findall(text) if not (path.parent / link.split("#")[0]).exists()]
    assert not missing
