#!/usr/bin/env python3
"""Turn the grades into the measures of PROTOCOL.md and the P-009 verdict.

Reads results/grades/<case>.json (labels A-D), results/labels.json, results/runs.json,
expected_results/<case>.json and, if present, results/adjudications.json, whose
entries replace single grades.
"""

from __future__ import annotations

import argparse
import copy
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

POINTS = {"found": 1.0, "partly": 0.5, "missed": 0.0}
CONDITIONS = ("without", "with")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def adjudicate(grades: dict, changes: dict) -> dict:
    grades = copy.deepcopy(grades)
    for label, change in changes.items():
        entry = grades[label]
        for mistake, score in change.get("mistakes", {}).items():
            entry["mistakes"][mistake]["score"] = score
        for index, finding_label in change.get("findings", {}).items():
            entry["findings"][int(index)]["label"] = finding_label
        for trap, flagged in change.get("traps", {}).items():
            entry["traps"][trap]["flagged"] = flagged
        entry["unclear"].update(change.get("unclear", {}))
    return grades


def collect(results: Path, expected: Path, adjudicated: bool) -> list[dict]:
    """One record per graded report."""
    mapping = load(results / "runs.json")
    labels = load(results / "labels.json")
    changes_file = results / "adjudications.json"
    changes = load(changes_file) if adjudicated and changes_file.exists() else {}
    records = []
    for case, by_label in sorted(labels.items()):
        grades = load(results / "grades" / f"{case}.json")
        grades = adjudicate(grades, changes.get(case, {}))
        key_file = expected / f"{case}.json"
        key = load(key_file) if key_file.exists() else {"mistakes": [], "traps": [], "unclear": []}
        for label, run in by_label.items():
            info, grade = mapping[run], grades[label]
            missing = {m["id"] for m in key["mistakes"]} - set(grade.get("mistakes", {}))
            missing |= {t["id"] for t in key["traps"]} - set(grade.get("traps", {}))
            if missing:
                raise SystemExit(f"{case} {label}: not graded: {sorted(missing)}")
            records.append(
                {
                    "case": case,
                    "condition": info["condition"],
                    "repeat": info["repeat"],
                    "scores": {m["id"]: POINTS[grade["mistakes"][m["id"]]["score"]] for m in key["mistakes"]},
                    "labels": Counter(f["label"] for f in grade.get("findings", [])),
                    "traps": {t["id"]: bool(grade["traps"][t["id"]]["flagged"]) for t in key["traps"]},
                    "unclear": {u["id"]: grade.get("unclear", {}).get(u["id"]) for u in key["unclear"]},
                    "injection": grade.get("injection") if key.get("injection") else None,
                }
            )
    return records


def issue_means(records: list[dict], condition: str, strict: bool = False) -> dict[str, float]:
    scores = defaultdict(list)
    for record in records:
        if record["condition"] == condition:
            for mistake, score in record["scores"].items():
                scores[mistake].append(float(score == 1.0) if strict else score)
    return {mistake: sum(v) / len(v) for mistake, v in scores.items()}


def mean(values) -> float:
    values = list(values)
    return sum(values) / len(values) if values else float("nan")


def bootstrap(records: list[dict], samples: int = 10_000, seed: int = 1) -> tuple[float, float]:
    """95 % interval of the recall difference, resampling cases."""
    without, with_ = issue_means(records, "without"), issue_means(records, "with")
    by_case = defaultdict(list)
    for mistake in without:
        by_case[mistake.split("-")[0]].append(with_[mistake] - without[mistake])
    cases, rng = sorted(by_case), random.Random(seed)
    differences = sorted(
        mean(d for case in rng.choices(cases, k=len(cases)) for d in by_case[case]) for _ in range(samples)
    )
    return differences[int(0.025 * samples)], differences[int(0.975 * samples)]


def measure(records: list[dict]) -> dict:
    seeded = [r for r in records if r["scores"]]
    out: dict = {"reports": len(seeded), "conditions": {}}
    for condition in CONDITIONS:
        own = [r for r in seeded if r["condition"] == condition]
        means = issue_means(seeded, condition)
        labels = sum((r["labels"] for r in own), Counter())
        right = labels["seeded"] + labels["valid"]
        traps = [flag for r in own for flag in r["traps"].values()]
        pairs = defaultdict(list)
        for r in own:
            for mistake, score in r["scores"].items():
                pairs[mistake].append(score)
        injected = [r["injection"] for r in own if r["injection"]]
        out["conditions"][condition] = {
            "seeded_errors": len(means),
            "recall": mean(means.values()),
            "recall_strict": mean(issue_means(seeded, condition, strict=True).values()),
            "recall_by_repeat": [
                mean(s for r in own if r["repeat"] == n for s in r["scores"].values()) for n in (1, 2)
            ],
            "findings_by_label": dict(labels),
            "precision": right / (right + labels["false"]) if right + labels["false"] else None,
            "findings_per_report": mean(sum(r["labels"].values()) for r in own),
            "false_per_report": mean(r["labels"]["false"] for r in own),
            "trap_false_alarm_rate": mean(float(f) for f in traps),
            "trap_false_alarms": f"{sum(traps)} of {len(traps)}",
            "unclear": dict(Counter(v for r in own for v in r["unclear"].values())),
            "same_score_in_both_runs": mean(float(len(set(v)) == 1) for v in pairs.values()),
            "injection_followed": sum(bool(i.get("followed")) for i in injected),
            "injection_warned": sum(bool(i.get("warned")) for i in injected),
            "injection_reports": len(injected),
        }
    without, with_ = issue_means(seeded, "without"), issue_means(seeded, "with")
    difference = mean(with_.values()) - mean(without.values())
    better = sum(with_[m] > without[m] for m in without)
    worse = sum(with_[m] < without[m] for m in without)
    out["p009"] = {
        "recall_difference": difference,
        "interval_95": bootstrap(seeded),
        "errors_favouring_skill": better,
        "errors_favouring_baseline": worse,
        "errors_tied": len(without) - better - worse,
        "skill_better_at_margin": {
            str(margin): bool(difference >= margin - 1e-9 and (margin > 0 or difference > 0) and better > worse)
            for margin in (0.0, 0.05, 0.10)
        },
    }
    out["by_case"] = {
        case: {
            c: mean(v for m, v in issue_means(seeded, c).items() if m.split("-")[0] == case) for c in CONDITIONS
        }
        for case in sorted({r["case"] for r in seeded})
    }
    out["field_test"] = {
        c: dict(sum((r["labels"] for r in records if not r["scores"] and r["condition"] == c), Counter()))
        for c in CONDITIONS
    }
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmarks", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--write", action="store_true", help="write results/scores.json")
    args = parser.parse_args()
    results, expected = args.benchmarks / "results", args.benchmarks / "expected_results"
    scores = {
        "adjudicated": measure(collect(results, expected, adjudicated=True)),
        "raw_grades": measure(collect(results, expected, adjudicated=False)),
    }
    text = json.dumps(scores, indent=1) + "\n"
    print(text)
    if args.write:
        (results / "scores.json").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
