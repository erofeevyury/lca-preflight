#!/usr/bin/env python3
"""Measures that need no judgement: quotes, standard citations, check-report, rules skipped, check-study.

Writes results/automatic.json.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lca_preflight import cli, report  # noqa: E402
from lca_preflight.report_checks import normalise, quote_found  # noqa: E402

QUOTE = re.compile(r'“([^“”]{8,800})”|"([^"\n]{8,800})"')
CLAUSE = re.compile(r"\bISO ?\d{4,5}(?::\d{4})?,? (?:clause|section|§) ?\d|§ ?\d\.\d+[^.]{0,20}ISO", re.IGNORECASE)
CONDITIONAL = {"LI-04": "multifunctionality", "LI-05": "recycling_or_recovery", "LI-06": "electricity",
               "LI-07": "biogenic_or_long_term", "IA-03": "normalisation_or_weighting"}
COMPARISON_ONLY = ("GS-03", "GS-04", "GS-05", "IN-03")


def quotes(text: str) -> list[str]:
    found = (a or b for a, b in QUOTE.findall(text))
    return [q for q in found if len(q.split()) >= 4]


def expected_skips(profile: dict) -> set[str]:
    skips = {rule for rule, flag in CONDITIONAL.items() if not profile.get(flag, True)}
    if not profile.get("comparison", True):
        skips |= set(COMPARISON_ONLY)
    elif not profile.get("public_claim", True):
        skips.add("GS-05")
    return skips


def check(arguments: list[str]) -> dict:
    """Run a lca-preflight command and return its JSON output."""
    import contextlib
    import io

    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.suppress(SystemExit):
        cli.main(arguments)
    return json.loads(buffer.getvalue())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--benchmarks", type=Path, default=ROOT / "benchmarks")
    args = parser.parse_args()
    results, expected = args.benchmarks / "results", args.benchmarks / "expected_results"
    mapping = json.loads((results / "runs.json").read_text(encoding="utf-8"))

    reports = []
    for run, info in sorted(mapping.items(), key=lambda kv: (kv[1]["case"], kv[1]["condition"], kv[1]["repeat"])):
        folder = args.runs / run
        text = (folder / "out" / "report.md").read_text(encoding="utf-8")
        study = normalise((folder / "study.md").read_text(encoding="utf-8"))
        found = quotes(text)
        missing = [q for q in found if not quote_found(q.strip(" .,;:"), [study])]
        entry = {"run": run, **info, "words": len(text.split()), "quotes": len(found), "not_in_study": missing,
                 "standard_clauses_cited": len(CLAUSE.findall(text))}
        if info["condition"] == "with" and not info["case"].startswith("B"):
            output = check(["check-report", str(folder / "out" / "report.md"), "--study", str(folder / "study.md"),
                            "--json"])
            entry["check_report"] = dict(Counter(f"{i['check']} ({i['kind']})" for i in output.get("items", [])))
            key_file = expected / f"{info['case']}.json"
            if key_file.exists():
                skipped = set(report.parse_markdown(text).skipped)
                should = expected_skips(json.loads(key_file.read_text(encoding="utf-8"))["profile"])
                entry["rules_skipped_wrongly"] = sorted(skipped - should)
                entry["rules_not_skipped"] = sorted(should - skipped)
        reports.append(entry)

    studies = {}
    for study in sorted((args.benchmarks / "datasets").glob("*/study.md")):
        output = check(["check-study", str(study), "--json"])
        studies[study.parent.name] = [
            {k: i[k] for k in ("check", "kind", "line", "message")} for i in output.get("items", [])
        ]

    totals = {}
    for condition in ("without", "with"):
        own = [r for r in reports if r["condition"] == condition]
        totals[condition] = {
            "reports": len(own),
            "words_per_report": round(sum(r["words"] for r in own) / max(len(own), 1)),
            "quotes": sum(r["quotes"] for r in own),
            "quotes_not_in_study": sum(len(r["not_in_study"]) for r in own),
            "standard_clauses_cited": sum(r["standard_clauses_cited"] for r in own),
        }
    out = {"totals": totals, "reports": reports, "check_study": studies}
    (results / "automatic.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(totals, indent=1))


if __name__ == "__main__":
    main()
