"""Command line: ``lca-preflight check-study`` and ``lca-preflight check-report``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__, document, report, report_checks, results, rules, study
from .errors import InputError
from .textio import read_text

STUDY_PREFACE = "Computed mismatches and word-pattern hints, not judgements. Check each one in the study."
REPORT_PREFACE = "What can be checked mechanically. It does not say whether a finding is right."
EXIT_CODES = "Exit codes: 0 nothing beyond notes; 1 something to look at; 2 the check could not run."


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lca-preflight",
        description="Local, deterministic checks. No text leaves your computer.",
        epilog=EXIT_CODES,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("check-study", help="check the study's numbers and wording", epilog=EXIT_CODES)
    one.add_argument("study", type=Path, help="Markdown or plain-text file, UTF-8")
    one.add_argument("--json", action="store_true", help="print JSON instead of text")
    two = commands.add_parser("check-report", help="check an assistant's review against the study", epilog=EXIT_CODES)
    two.add_argument("report", type=Path, help="the review, as Markdown or JSON")
    two.add_argument("--study", type=Path, required=True, help="the study that was reviewed")
    two.add_argument("--supplement", type=Path, action="append", default=[], help="repeat for each supplement file")
    two.add_argument("--json", action="store_true", help="print JSON instead of text")
    return parser


def _run(args: argparse.Namespace) -> tuple[str, list[results.Item], list[str], list[str], str]:
    if args.command == "check-study":
        items, notes = study.check_study(document.parse(read_text(args.study)))
        return f"study checks on {args.study.name}", items, notes, [args.study.name], STUDY_PREFACE
    materials = [read_text(path) for path in [args.study, *args.supplement]]
    parsed = report.parse(args.report.name, read_text(args.report))
    items, notes = report_checks.check_report(parsed, materials, rules.load())
    names = [args.report.name, args.study.name, *(p.name for p in args.supplement)]
    return f"report check of {args.report.name} against {args.study.name}", items, notes, names, REPORT_PREFACE


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    try:
        title, items, notes, inputs, preface = _run(args)
    except InputError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(results.as_json(args.command, inputs, items, notes))
    else:
        print(results.as_text(title, preface, items, notes), end="")
    return 1 if any(item.kind != "note" for item in items) else 0
