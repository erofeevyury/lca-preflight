#!/usr/bin/env python3
"""Put the reports of each case into one folder under random labels A, B, C and D.

Parts that only the skill writes (rule IDs, source lines, run record, lists of rules
without findings, limits, AI-use statement) are removed. The format can still show
which condition a report came from, so grading is only partly blind.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import secrets
import shutil
from pathlib import Path

DROP_SECTIONS = ("nothing found", "skipped", "limits", "ai-use", "ai use", "run record")
RULE_ID = re.compile(r"\b(?:GS|SB|LI|IA|IN|RC)-\d{2}\b")


def neutralise(report: str) -> str:
    if "LCA Preflight" not in report and not re.search(r"(?m)^#{3,5} *\**F-\d{3}", report):
        return report
    lines, kept, skipping, preamble = report.split("\n"), [], False, True
    for line in lines:
        heading = re.match(r"(#{1,3}) +(.*)", line)
        if heading:
            title = heading[2].lower()
            preamble = preamble and not ("finding" in title or "warning" in title or "major" in title)
            skipping = any(name in title for name in DROP_SECTIONS)
        if preamble or skipping or re.match(r"\s*[-*]? *\**Source:", line):
            continue
        line = re.sub(r"^(#{3,5}) *\**F-\d{3}\**[^·\n]*·[^·\n]*·", r"\1 Item:", line)
        line = re.sub(r" ?· ?(?:ILCD[^·]*|good practice)(?= ·|$)", "", line)
        line = re.sub(r" ?· ?related: .*$", "", line)
        line = re.sub(r"\(?\b(?:ILCD-PROV|LAURENT-2020)\b[^);]*\)?", "", line)
        line = RULE_ID.sub("", re.sub(r"\bF-\d{3}\b:?", "", line))
        kept.append(line)
    if preamble:  # no findings part at all, for example a refusal: keep the text
        return RULE_ID.sub("", report)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(kept)).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--mapping", type=Path, required=True)
    parser.add_argument("--keys", type=Path, required=True, help="folder with <case>.json answer keys")
    parser.add_argument("--studies", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--labels", type=Path, required=True, help="JSON file to write: case -> label -> run")
    parser.add_argument("--cases", nargs="+", required=True)
    args = parser.parse_args()

    mapping = json.loads(args.mapping.read_text(encoding="utf-8"))
    rng = random.Random(secrets.randbits(64))
    labels = {}
    for case in args.cases:
        runs = sorted(run for run, info in mapping.items() if info["case"] == case)
        rng.shuffle(runs)
        folder = args.out / case
        folder.mkdir(parents=True)
        shutil.copyfile(args.studies / f"{case}.md", folder / "study.md")
        key = args.keys / f"{case}.json"
        if key.exists():
            shutil.copyfile(key, folder / "key.json")
        labels[case] = {}
        for label, run in zip("ABCD", runs):
            report = (args.runs / run / "out" / "report.md").read_text(encoding="utf-8")
            (folder / f"{label}.md").write_text(neutralise(report), encoding="utf-8")
            labels[case][label] = run
    args.labels.write_text(json.dumps(labels, indent=1) + "\n", encoding="utf-8")
    print(f"prepared {len(labels)} cases in {args.out}")


if __name__ == "__main__":
    main()
