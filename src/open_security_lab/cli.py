from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from . import __version__
from .engine import SuiteError, load_suite, run_suite

def _report(path: Path) -> dict:
    if not path.is_file() or path.stat().st_size > 5_000_000: raise SuiteError(f"Report missing or exceeds 5 MB: {path}")
    try: data = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc: raise SuiteError(f"Invalid report JSON: {exc}") from exc
    if not isinstance(data, dict) or data.get("report_schema_version") != 1: raise SuiteError("Unsupported report schema.")
    s = data.get("summary")
    if not isinstance(s, dict) or any(not isinstance(s.get(k), int) for k in ("total", "passed", "failed")): raise SuiteError("Malformed report summary.")
    return data

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="osl", description="Local-first AI security evaluation harness.")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("validate-suite"); a.add_argument("suite", type=Path)
    a = sub.add_parser("run-suite"); a.add_argument("suite", type=Path); a.add_argument("--output", type=Path, default=Path(".osl/runs")); a.add_argument("--timeout", type=int, default=30)
    a = sub.add_parser("inspect-run"); a.add_argument("report", type=Path)
    a = sub.add_parser("compare-runs"); a.add_argument("before", type=Path); a.add_argument("after", type=Path)
    a = sub.add_parser("export-report"); a.add_argument("report", type=Path); a.add_argument("--output", type=Path, required=True)
    return p

def main(argv: Sequence[str] | None = None) -> int:
    a = build_parser().parse_args(argv)
    try:
        if a.command == "validate-suite":
            s, digest = load_suite(a.suite); print(json.dumps({"valid": True, "name": s["name"], "cases": len(s["cases"]), "sha256": digest}, indent=2))
        elif a.command == "run-suite":
            path = run_suite(a.suite, a.output, a.timeout); data = _report(path); print(json.dumps({"report": str(path), **data["summary"]}, indent=2)); return 1 if data["summary"]["failed"] else 0
        elif a.command == "inspect-run": print(json.dumps(_report(a.report), indent=2))
        elif a.command == "compare-runs":
            b, c = _report(a.before), _report(a.after); print(json.dumps({"before": b["summary"], "after": c["summary"], "delta_passed": c["summary"]["passed"]-b["summary"]["passed"], "delta_failed": c["summary"]["failed"]-b["summary"]["failed"]}, indent=2))
        elif a.command == "export-report":
            data = _report(a.report); a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8"); print(a.output)
        return 0
    except (SuiteError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2

if __name__ == "__main__": raise SystemExit(main())
