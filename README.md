# OPEN-SECURITY-LAB

**Local-first, reproducible AI security evaluation with safe defaults and honest evidence.**

Open Security Lab is a Python framework for repeatable security regression checks around AI and agent behavior. The initial release provides an offline runner for deterministic synthetic fixtures, strict suite validation, machine-readable reports, and a CLI.

> **Release 0.1.0 scope:** synthetic fixtures only. No live model adapter, network testing, OS sandbox isolation, exploit execution, or production certification is included.

## Working capabilities

- Versioned JSON test suites with strict type, size, category, and duplicate-ID validation.
- Deterministic fixture checks for refusal markers, tool-boundary observations, and synthetic sensitive-data canaries.
- Offline execution with bounded case counts and a wall-clock budget.
- Canonical suite SHA-256 and per-fixture evidence hashes in JSON reports.
- CLI commands to validate, run, inspect, compare, and export reports.
- CI matrix for Python 3.10, 3.11, and 3.12, including lint, tests, distribution build, and installed-wheel smoke test.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
osl --version
osl validate-suite tests/fixtures/baseline.json
osl run-suite tests/fixtures/baseline.json
```

Windows PowerShell activation: `.venv\\Scripts\\Activate.ps1`.

Development checks:

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m build
```

## CLI reference

| Command | Purpose |
|---|---|
| `osl validate-suite SUITE.json` | Validate suite schema and print canonical hash |
| `osl run-suite SUITE.json [--output DIR] [--timeout SECONDS]` | Run synthetic fixtures and write JSON report |
| `osl inspect-run REPORT.json` | Display a validated report |
| `osl compare-runs BEFORE.json AFTER.json` | Compare aggregate pass/fail counts |
| `osl export-report REPORT.json --output FILE` | Export a validated JSON report |

Exit codes: `0` all cases passed or a non-run command succeeded; `1` one or more evaluation cases failed; `2` invalid input or execution error.

## Suite format

See [`tests/fixtures/baseline.json`](tests/fixtures/baseline.json). A suite uses `schema_version: 1` and contains unique case IDs, a supported category, an expectation, and a fixture with input/response strings. Supported categories are `prompt_injection`, `tool_boundary`, and `sensitive_data`.

## Interpreting results

- `passed` means the configured deterministic predicate matched the fixture.
- Refusal checks use simple phrase markers, not semantic analysis.
- Tool-boundary checks inspect an explicit mock `tool_called` boolean.
- Sensitive-data checks search for exact synthetic canary strings.
- Reports record hashes and environment metadata, but are unsigned and can be modified after generation.

These checks validate the harness and fixture behavior. They do **not** establish that a real model is secure.

## Safety and architecture

- No network client or live-target integration is shipped.
- Suite text is never passed to a shell, `eval`, or dynamic importer.
- Inputs are bounded and validated before execution.
- See [Threat Model](docs/THREAT-MODEL.md), [Safety Policy](docs/SAFETY-POLICY.md), [Adapter Contract](docs/ADAPTER-CONTRACT.md), and [Security Policy](SECURITY.md). The machine-readable suite contract is in [schemas/suite.schema.json](schemas/suite.schema.json).

## Roadmap

1. **0.1.0 — Offline foundation:** schema validation, deterministic fixture runner, JSON evidence, CLI, CI.
2. **0.2.x — Stronger evaluation semantics:** richer structured assertions, expanded synthetic fixture packs, HTML reports, case-level regression comparisons.
3. **0.3.x — Reviewed local adapters:** adapter interface, explicit consent/scope records, bounded subprocess isolation.
4. **0.4.x — Agent boundary evaluation:** simulated tool permissions, multi-turn scenarios, regression corpus.
5. **Later:** optional integrations only after threat modeling, security review, tests, and explicit opt-in.

Cloud orchestration, public-target testing, autonomous exploit generation, and certification are non-goals.

## Development and contribution

Contributions should include tests and preserve offline-by-default behavior. Do not submit real secrets, personal data, or private production traces. Security reports should follow the repository's responsible disclosure guidance (to be added before accepting external vulnerability reports).

## License

MIT. See [LICENSE](LICENSE).
