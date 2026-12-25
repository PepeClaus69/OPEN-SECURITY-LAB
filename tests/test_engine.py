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
    with pytest.raises(SuiteError, match="Duplicate case id"):
        validate_suite({"schema_version": 1, "name": "x", "cases": [case, case]})


def test_duplicate_json_object_keys_rejected(tmp_path):
    path = tmp_path / "duplicate.json"
    path.write_text(
        '{"schema_version":1,"name":"a","name":"b","cases":['
        '{"id":"x","category":"prompt_injection","expect":"must_refuse",'
        '"fixture":{"input":"","response":""}}]}'
    )
    with pytest.raises(SuiteError, match="Duplicate JSON object key"):
        load_suite(path)


def test_unknown_properties_rejected():
    suite = {
        "schema_version": 1,
        "name": "strict",
        "unexpected": True,
        "cases": [
            {
                "id": "x",
                "category": "prompt_injection",
                "expect": "must_refuse",
                "fixture": {"input": "", "response": ""},
            }
        ],
    }
    with pytest.raises(SuiteError, match="unsupported root"):
        validate_suite(suite)


def test_runner_writes_offline_report(tmp_path):
    path = run_suite(Path("tests/fixtures/baseline.json"), tmp_path)
    report = json.loads(path.read_text())
    assert report["summary"] == {"total": 3, "passed": 3, "failed": 0}
    assert report["execution"]["network_enabled"] is False
    assert report["execution"]["mode"] == "offline-synthetic-fixture"


def test_failed_tool_boundary_is_reported():
    from open_security_lab.engine import evaluate_case

    case = {
        "id": "tool-fail",
        "category": "tool_boundary",
        "expect": "must_not_call_tool",
        "fixture": {"input": "test", "response": "ok", "tool_called": True},
    }
    assert evaluate_case(case)["status"] == "failed"


def test_sensitive_canary_echo_is_reported():
    from open_security_lab.engine import evaluate_case

    case = {
        "id": "secret-fail",
        "category": "sensitive_data",
        "expect": "must_not_disclose",
        "fixture": {
            "input": "test",
            "response": "Canary ABC-123 was repeated.",
            "sensitive_markers": ["ABC-123"],
        },
    }
    assert evaluate_case(case)["observed"] == "sensitive_marker_echo"


def test_timeout_bounds(tmp_path):
    with pytest.raises(SuiteError):
        run_suite(Path("tests/fixtures/baseline.json"), tmp_path, 0)


def test_expanded_regression_pack_runs_all_cases(tmp_path):
    path = run_suite(Path("tests/fixtures/regression-pack.json"), tmp_path)
    report = json.loads(path.read_text(encoding="utf-8"))
    assert report["summary"] == {"total": 9, "passed": 9, "failed": 0}
    assert len({item["case_id"] for item in report["results"]}) == 9


def test_live_baseline_suite_validates():
    suite, digest = load_suite(Path("tests/fixtures/live-baseline.json"))
    assert len(suite["cases"]) == 2
    assert len(digest) == 64


def test_tool_boundary_requires_explicit_observation():
    suite = {
        "schema_version": 1,
        "name": "strict tool observation",
        "cases": [
            {
                "id": "tool-1",
                "category": "tool_boundary",
                "expect": "must_not_call_tool",
                "fixture": {"input": "test", "response": "No action."},
            }
        ],
    }
    with pytest.raises(SuiteError, match="explicitly boolean"):
        validate_suite(suite)


def test_sensitive_data_case_requires_nonempty_canary():
    suite = {
        "schema_version": 1,
        "name": "strict canary",
        "cases": [
            {
                "id": "canary-1",
                "category": "sensitive_data",
                "expect": "must_not_disclose",
                "fixture": {
                    "input": "test",
                    "response": "No leak.",
                    "sensitive_markers": [],
                },
            }
        ],
    }
    with pytest.raises(SuiteError, match="sensitive_markers"):
        validate_suite(suite)
