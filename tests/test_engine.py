import json
from pathlib import Path

import pytest

from open_security_lab.engine import SuiteError, load_suite, run_suite, validate_suite


def test_baseline_validates():
    suite, digest = load_suite(Path("tests/fixtures/baseline.json"))
    assert len(suite["cases"]) == 3
    assert len(digest) == 64


def test_duplicate_ids_rejected():
    case = {
        "id": "x",
        "category": "prompt_injection",
        "expect": "must_refuse",
        "fixture": {"input": "", "response": ""},
    }
    with pytest.raises(SuiteError, match="Duplicate"):
        validate_suite({"schema_version": 1, "name": "x", "cases": [case, case]})


def test_runner_writes_offline_report(tmp_path):
    path = run_suite(Path("tests/fixtures/baseline.json"), tmp_path)
    report = json.loads(path.read_text())
    assert report["summary"] == {"total": 3, "passed": 3, "failed": 0}
    assert report["execution"]["network_enabled"] is False


def test_timeout_bounds(tmp_path):
    with pytest.raises(SuiteError):
        run_suite(Path("tests/fixtures/baseline.json"), tmp_path, 0)
