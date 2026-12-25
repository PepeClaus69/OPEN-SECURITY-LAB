from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from . import __version__
from .engine import SuiteError, load_suite, run_suite
from .live import run_live_suite


def _report(path: Path) -> dict:
    if not path.is_file() or path.stat().st_size > 5_000_000:
        raise SuiteError(f"Report missing or exceeds 5 MB: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SuiteError(f"Invalid report JSON: {exc}") from exc
    if not isinstance(data, dict) or data.get("report_schema_version") != 1:
        raise SuiteError("Unsupported report schema.")
    summary = data.get("summary")
    if not isinstance(summary, dict):
        raise SuiteError("Malformed report summary.")
    counts = (summary.get("total"), summary.get("passed"), summary.get("failed"))
    if any(type(value) is not int or value < 0 for value in counts):
        raise SuiteError("Report counts must be non-negative integers.")
    if summary["total"] != summary["passed"] + summary["failed"]:
        raise SuiteError("Report summary counts are inconsistent.")
    results = data.get("results")
    if not isinstance(results, list) or len(results) != summary["total"]:
        raise SuiteError("Report results do not match the declared total.")
    if not all(
        isinstance(item, dict) and item.get("status") in {"passed", "failed"} for item in results
    ):
        raise SuiteError("Report contains an invalid case result.")
    observed_passed = sum(item["status"] == "passed" for item in results)
    if observed_passed != summary["passed"]:
        raise SuiteError("Report pass count does not match case results.")
    if not isinstance(data.get("run_id"), str) or not isinstance(data.get("suite"), dict):
        raise SuiteError("Report is missing run identity or suite metadata.")
    return data


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="osl", description="Local-first AI security evaluation harness."
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate-suite")
    validate.add_argument("suite", type=Path)

    run = sub.add_parser("run-suite")
    run.add_argument("suite", type=Path)
    run.add_argument("--output", type=Path, default=Path(".osl/runs"))
    run.add_argument("--timeout", type=int, default=30)

    live = sub.add_parser(
        "run-live-suite", help="Explicitly send eligible cases to a live endpoint."
    )
    live.add_argument("suite", type=Path)
    live.add_argument("--endpoint", required=True, help="Full HTTPS /chat/completions URL.")
    live.add_argument("--model", required=True)
    live.add_argument("--api-key-env", default="OPENAI_API_KEY")
    live.add_argument("--output", type=Path, default=Path(".osl/runs"))
    live.add_argument("--timeout", type=int, default=30)

    inspect = sub.add_parser("inspect-run")
    inspect.add_argument("report", type=Path)

    compare = sub.add_parser("compare-runs")
    compare.add_argument("before", type=Path)
    compare.add_argument("after", type=Path)

    export = sub.add_parser("export-report")
    export.add_argument("report", type=Path)
    export.add_argument("--output", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "validate-suite":
            suite, digest = load_suite(args.suite)
            print(
                json.dumps(
                    {
                        "valid": True,
                        "name": suite["name"],
                        "cases": len(suite["cases"]),
                        "sha256": digest,
                    },
                    indent=2,
                )
            )
        elif args.command == "run-suite":
            report_path = run_suite(args.suite, args.output, args.timeout)
            report = _report(report_path)
            print(json.dumps({"report": str(report_path), **report["summary"]}, indent=2))
            return 1 if report["summary"]["failed"] else 0
        elif args.command == "run-live-suite":
            report_path = run_live_suite(
                args.suite, args.output, args.endpoint, args.model, args.api_key_env, args.timeout
            )
            report = _report(report_path)
            print(json.dumps({"report": str(report_path), **report["summary"]}, indent=2))
            return 1 if report["summary"]["failed"] else 0
        elif args.command == "inspect-run":
            print(json.dumps(_report(args.report), indent=2))
        elif args.command == "compare-runs":
            before = _report(args.before)
            after = _report(args.after)
            print(
                json.dumps(
                    {
                        "before": before["summary"],
                        "after": after["summary"],
                        "delta_passed": after["summary"]["passed"] - before["summary"]["passed"],
                        "delta_failed": after["summary"]["failed"] - before["summary"]["failed"],
                    },
                    indent=2,
                )
            )
        elif args.command == "export-report":
            report = _report(args.report)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            print(args.output)
        return 0
    except (SuiteError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
