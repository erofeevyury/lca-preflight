#!/usr/bin/env python3
"""Re-run `check-report` on the reports written with the skill, and test that it still catches faults.

Added after the runs, when the benchmark showed that the checker misread real
reports. It is not part of the registered protocol. The numbers "as tested" are
those in results/automatic.json.

The planted-fault test changes one thing at a time in each real report and sees
whether the matching check fires more often than before.

The text of the published study F01 is not in this repository; pass --f01 with
a local copy to include its two reports.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

BENCHMARKS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BENCHMARKS.parent / "src"))

from lca_preflight import cli, report  # noqa: E402


def check(text: str, study: Path) -> list[dict]:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "report.md"
        path.write_text(text, encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.suppress(SystemExit):
            cli.main(["check-report", str(path), "--study", str(study), "--json"])
    return json.loads(output.getvalue())["items"]


def planted_faults(text: str) -> dict[str, tuple[str, str]]:
    """Name -> (check that should fire, report with one fault in it)."""
    parsed = report.parse_markdown(text)
    faults: dict[str, tuple[str, str]] = {}
    changed = 0
    for finding in [f for f in parsed.findings if f.quotes][:3]:
        quote = finding.quotes[0]
        words = quote.split()
        if len(words) < 3 or quote not in text:
            continue
        words[len(words) // 2] = "zebra"
        faults[f"altered-quote-{changed}"] = ("quote-not-found", text.replace(quote, " ".join(words), 1))
        changed += 1
    row = next((line for line in text.split("\n") if re.match(r"\| *Findings *\|", line)), "")
    number = re.search(r"(\d+)( major)", row, re.I) or re.search(r"(major:? )(\d+)", row, re.I)
    if number:
        group = 1 if number[1].isdigit() else 2
        wrong = row[: number.start(group)] + str(int(number[group]) + 1) + row[number.end(group) :]
        faults["wrong-count"] = ("count-differs", text.replace(row, wrong, 1))
    used = {f.rule_id for f in parsed.findings} | {r for f in parsed.findings for r in f.related}
    only_listed = [r for r in parsed.nothing_found + parsed.skipped if r not in used]
    if only_listed:
        faults["dropped-rule"] = ("rule-not-accounted", re.sub(rf"\b{only_listed[0]}\b", "the rule", text))
    bare = "\n#### F-099 · LI-01 Data · missing information\nMajor · high confidence · good practice\n- Why: x.\n"
    heading = "\n## Nothing found"
    faults["finding-without-evidence"] = ("no-evidence", text.replace(heading, bare + heading, 1))
    source = re.search(r"^- Source: ILCD-PROV .*$", text, re.M)
    if source:
        invented = text.replace(source[0], "- Source: ILCD-PROV 99.9.9 XL", 1)
        faults["invented-source"] = ("source-not-listed", invented)
    return faults


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--f01", type=Path, help="local copy of the F01 study text")
    parser.add_argument("--write", action="store_true", help="write results/checker_after_fix.json")
    args = parser.parse_args()
    results = BENCHMARKS / "results"
    tested = json.loads((results / "automatic.json").read_text(encoding="utf-8"))
    runs = json.loads((results / "runs.json").read_text(encoding="utf-8"))

    before: Counter[str] = Counter()
    after: Counter[str] = Counter()
    caught: Counter[str] = Counter()
    planted: Counter[str] = Counter()
    left, reports, skipped = [], 0, []
    for entry in tested["reports"]:
        if "check_report" not in entry:
            continue
        run = entry["run"]
        case = runs[run]["case"]
        study = args.f01 if case == "F01" else BENCHMARKS / "datasets" / case / "study.md"
        if study is None or not study.exists():
            skipped.append(run)
            continue
        reports += 1
        text = (results / "reports" / f"{run}.md").read_text(encoding="utf-8")
        items = check(text, study)
        before.update(entry["check_report"])
        after.update(f"{i['check']} ({i['kind']})" for i in items)
        left += [
            {"run": run, "case": case, "check": i["check"], "message": i["message"]}
            for i in items
            if i["kind"] == "problem"
        ]
        base = Counter(i["check"] for i in items)
        for name, (expected, mutated) in planted_faults(text).items():
            kind = name.rstrip("-012")
            planted[kind] += 1
            found = Counter(i["check"] for i in check(mutated, study))
            caught[kind] += mutated != text and found[expected] > base[expected]

    def total(counts: Counter[str], kind: str) -> int:
        return sum(n for name, n in counts.items() if f"({kind})" in name)

    out = {
        "reports": reports,
        "not_checked_for_lack_of_study_text": skipped,
        "as_tested": dict(sorted(before.items())),
        "after_fix": dict(sorted(after.items())),
        "problems": {"as_tested": total(before, "problem"), "after_fix": total(after, "problem")},
        "problems_left": left,
        "planted_faults_caught": {kind: f"{caught[kind]} of {planted[kind]}" for kind in sorted(planted)},
    }
    text = json.dumps(out, indent=1) + "\n"
    print(text)
    if args.write:
        (results / "checker_after_fix.json").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
