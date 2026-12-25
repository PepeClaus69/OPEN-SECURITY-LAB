from open_security_lab.cli import main


def test_validate_cli(capsys):
    assert main(["validate-suite", "tests/fixtures/baseline.json"]) == 0
    assert '"valid": true' in capsys.readouterr().out


def test_run_cli(tmp_path, capsys):
    assert main(["run-suite", "tests/fixtures/baseline.json", "--output", str(tmp_path)]) == 0
    assert '"passed": 3' in capsys.readouterr().out
