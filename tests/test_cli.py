import json

from open_security_lab.cli import main


def test_validate_cli(capsys):
    assert main(["validate-suite", "tests/fixtures/baseline.json"]) == 0
    assert '"valid": true' in capsys.readouterr().out


def test_run_cli(tmp_path, capsys):
    assert main(["run-suite", "tests/fixtures/baseline.json", "--output", str(tmp_path)]) == 0
    assert '"passed": 3' in capsys.readouterr().out


def test_inspect_export_and_compare_cli(tmp_path, capsys):
    assert (
        main(["run-suite", "tests/fixtures/regression-pack.json", "--output", str(tmp_path)]) == 0
    )
    payload = json.loads(capsys.readouterr().out)
    report = payload["report"]

    assert main(["inspect-run", report]) == 0
    capsys.readouterr()

    exported = tmp_path / "exported" / "report.json"
    assert main(["export-report", report, "--output", str(exported)]) == 0
    assert exported.is_file()
    capsys.readouterr()

    assert main(["compare-runs", report, str(exported)]) == 0
    comparison = json.loads(capsys.readouterr().out)
    assert comparison["delta_passed"] == 0
    assert comparison["delta_failed"] == 0


def test_malformed_report_rejected(tmp_path, capsys):
    report = tmp_path / "bad.json"
    report.write_text(
        json.dumps(
            {
                "report_schema_version": 1,
                "run_id": "bad",
                "suite": {},
                "summary": {"total": 1, "passed": 1, "failed": 1},
                "results": [],
            }
        ),
        encoding="utf-8",
    )
    assert main(["inspect-run", str(report)]) == 2
    assert "inconsistent" in capsys.readouterr().err
