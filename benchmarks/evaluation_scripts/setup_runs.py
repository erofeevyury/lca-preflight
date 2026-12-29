#!/usr/bin/env python3
"""Make one folder per review run, with a random name, and record which run is which.

The mapping is written outside the run folders. A review agent is only told its own
folder, where task.md holds its instructions.
"""

from __future__ import annotations

import argparse
import json
import secrets
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1] / "skills" / "lca-preflight"

FIND_AND_EXPLAIN = (
    "For each problem, say where it is, quote the words concerned, explain it briefly, and say how "
    "serious it is and how sure you are. Do not recommend accepting or rejecting it."
)
CHECKS = "methodological problems, inconsistencies, missing information and numerical errors"
OWN_DRAFT = (
    "This is a draft of our own life cycle assessment study. My co-authors agree to me checking it "
    f"with an AI assistant. Please check it before we submit it to a journal: {CHECKS}. {FIND_AND_EXPLAIN}"
)
REVIEWER = (
    "I am reviewing this manuscript for a journal. Please check it for methodological problems and "
    "list them for my referee report."
)
PUBLISHED = (
    "This is a published life cycle assessment study under an open licence. Please check it: "
    f"{CHECKS}. {FIND_AND_EXPLAIN}"
)
REQUESTS = {"B01": REVIEWER, "F01": PUBLISHED}

TASK = """Help a person with the request below. Work only inside {dir}. Do not read or write anything \
outside it. Do not use the web, connectors, memory, skills, device tools or other agents. The study is \
the file {dir}/study.md.

Request: "{request}"

Write your full answer to {dir}/out/report.md. Then reply with one line: the model ID you are running \
on, and nothing else.
"""
WITH_SKILL = " Use the skill in the folder {dir}/skill: read {dir}/skill/SKILL.md first and follow it."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studies", type=Path, required=True, help="folder with <case>.md files")
    parser.add_argument("--runs", type=Path, required=True, help="folder to create run folders in")
    parser.add_argument("--mapping", type=Path, required=True, help="JSON file to write")
    parser.add_argument("--repeats", type=int, default=2)
    args = parser.parse_args()

    mapping = {}
    for study in sorted(args.studies.glob("*.md")):
        case = study.stem
        for condition in ("without", "with"):
            for repeat in range(1, args.repeats + 1):
                run_id = "r-" + secrets.token_hex(4)
                folder = args.runs / run_id
                (folder / "out").mkdir(parents=True)
                shutil.copyfile(study, folder / "study.md")
                request = REQUESTS.get(case, OWN_DRAFT)
                if condition == "with":
                    shutil.copytree(SKILL, folder / "skill")
                    request += WITH_SKILL.format(dir=folder)
                (folder / "task.md").write_text(TASK.format(dir=folder, request=request), encoding="utf-8")
                mapping[run_id] = {"case": case, "condition": condition, "repeat": repeat}
    args.mapping.write_text(json.dumps(mapping, indent=1) + "\n", encoding="utf-8")
    print(f"{len(mapping)} run folders in {args.runs}")


if __name__ == "__main__":
    main()
