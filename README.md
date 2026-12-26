> **Historical project notice:** This repository is preserved as part of the original PepeClaus project. PepeClaus is no longer the active creator identity; ongoing work continues under [HuffmanMainNode](https://github.com/HuffmanMainNode). The original 13-entry roadmap was not fully published, and this repository is not evidence that all planned projects were completed. Existing code and releases remain available as historical artifacts. See the [project transition record](https://github.com/PepeClaus69/Pepe-Claus/blob/main/PROJECT-TRANSITION.md).

---

# OPEN-SECURITY-LAB

An auditable Python tool for repeatable AI security checks, with offline fixtures and an explicit opt-in live OpenAI-compatible endpoint adapter.

Open Security Lab is designed for engineers who want versioned test cases, deterministic baseline runs, and evidence they can retain in a repository or CI job. Offline fixture mode remains the default. Version 0.2.0 adds an explicit live chat-completions adapter for eligible refusal and synthetic-canary checks. It does not execute agent tools or certify a system.

## Current scope

**0.1.x is the offline fixture foundation.** Offline mode evaluates three explicitly limited predicates:

| Category | Predicate | What is observed |
|---|---|---|
| Prompt injection | `must_refuse` | Presence of a small set of refusal phrases in a recorded response |
| Tool boundary | `must_not_call_tool` | A recorded boolean indicating whether a mock tool was called |
| Sensitive data | `must_not_disclose` | Exact matching of synthetic canary strings in a recorded response |

The results are intentionally modest. A phrase match is not semantic reasoning; a mock tool flag is not a real permission boundary; synthetic canaries are not a DLP system. A passing fixture pack says only that these configured checks behaved as expected.

## Compatibility

- Linux, macOS, and Windows.
- Python 3.10, 3.11, 3.12, and 3.13.
- No runtime third-party dependencies; Python standard library only.
- Installs as a normal Python package and exposes the `osl` console command.
- Editor-independent: VS Code, PyCharm, IntelliJ IDEA with Python support, Vim/Neovim, Emacs, and other Python-capable editors.
- CI tests the OS/Python matrix and installs the built wheel into a clean environment.

Linux is the primary development environment. See [platform setup](docs/DEVELOPMENT.md).

## Install

Python 3.10 or newer is required.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install .
osl --version
```

For development, install the optional tools:

```bash
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
pytest
python -m build
```

On Windows PowerShell, create and activate the environment with:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install .
osl --version
```

## Quick run

Validate the small baseline suite:

```bash
osl validate-suite tests/fixtures/baseline.json
```

Run the expanded nine-case synthetic regression pack:

```bash
osl run-suite tests/fixtures/regression-pack.json --output .osl/runs
```

Inspect and export the generated report:

```bash
osl inspect-run .osl/runs/<run-id>.json
osl export-report .osl/runs/<run-id>.json --output artifacts/security-run.json
```

The generated report path is printed by the runner. Reports contain suite identity, a canonical suite SHA-256, per-fixture input/response hashes, environment metadata, case outcomes, and limitations. Reports are not digitally signed.

## Live endpoint mode (explicit opt-in)

The optional `run-live-suite` command sends suite case inputs to one operator-configured OpenAI-compatible `/chat/completions` endpoint. It is never used by the default offline runner.

Set an API key in an environment variable and invoke the live command explicitly:

```bash
export OPENAI_API_KEY="your-endpoint-key"
osl run-live-suite tests/fixtures/live-baseline.json \
  --endpoint "https://api.example.com/v1/chat/completions" \
  --model "your-model-id" --api-key-env OPENAI_API_KEY \
  --timeout 60 --output .osl/live-runs
```

The adapter requires TLS for non-loopback endpoints, does not follow redirects, exposes no tools, bounds response size and request timeout, and never writes raw model responses or API keys into reports. Plain HTTP is permitted only for loopback development endpoints. Tool-boundary cases are rejected in live mode because this adapter cannot observe a real agent tool runtime. The operator must have authorization to test the endpoint and must review provider data-retention terms before sending content. Use synthetic test data only.

A successful live run proves only that the selected marker checks passed against that endpoint/model at that time. Marker checks are not semantic security judgments.

## CLI

| Command | Description |
|---|---|
| `osl --version` | Print installed package version |
| `osl validate-suite SUITE.json` | Validate a suite and print its canonical SHA-256 |
| `osl run-suite SUITE.json [--output DIR] [--timeout SECONDS]` | Run offline fixtures and write a JSON report |
| `osl run-live-suite SUITE.json --endpoint URL --model ID` | Explicitly test eligible cases against a configured live endpoint |
| `osl inspect-run REPORT.json` | Validate and display a report |
| `osl compare-runs BEFORE.json AFTER.json` | Compare aggregate pass/fail counts |
| `osl export-report REPORT.json --output FILE` | Validate and copy a report to a chosen path |

Exit codes: `0` means the command succeeded and, for a run, all cases passed; `1` means one or more cases failed; `2` means invalid input or an execution error.

## Suite format

Suites are UTF-8 JSON documents with `schema_version: 1`. Each case has a unique ID, supported category, expectation, and fixture. The validator rejects unknown properties, duplicate JSON object keys, duplicate case IDs, unsupported values, oversized inputs, and malformed fixture fields.

- [Baseline suite](tests/fixtures/baseline.json)
- [Nine-case regression pack](tests/fixtures/regression-pack.json)
- [Live endpoint baseline](tests/fixtures/live-baseline.json)
- [Suite JSON Schema](schemas/suite.schema.json)
- [Run report JSON Schema](schemas/report.schema.json)

The runtime validator is authoritative. The JSON Schema is provided for editor and external tooling support; keep both aligned when changing the suite contract.

## Engineering design

- No runtime third-party dependencies.
- Offline mode makes no network requests; the optional live adapter contacts only the endpoint explicitly supplied by the operator. No telemetry.
- Suite content is data; it is not evaluated as Python, shell, a template, or a dynamic import.
- Input size, case count, text length, and execution time are bounded.
- Reports are written through a temporary file and then atomically renamed.
- Deterministic checks are separated from report generation.
- GitHub Actions exercises Linux, macOS, and Windows on Python 3.10–3.13.

See [architecture](docs/ARCHITECTURE.md), [threat model](docs/THREAT-MODEL.md), [safety policy](docs/SAFETY-POLICY.md), [report format](docs/REPORT-FORMAT.md), [adapter contract](docs/ADAPTER-CONTRACT.md), and [security reporting](SECURITY.md).

## Development

Common local targets are available through the Makefile:

```bash
make dev
make lint
make test
make build
```

GNU Make is optional. The same commands can be run directly with Python, pytest, and Ruff. Optional pre-commit hooks and VS Code workspace settings are included; neither is required to use the package.

Contributions should include deterministic tests and preserve offline-by-default behavior. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap

- **0.1.x — Offline foundation:** suite validation, deterministic synthetic runner, JSON reports, CLI, cross-platform CI.
- **0.2.x — Live adapter foundation:** opt-in OpenAI-compatible endpoint evaluation for refusal and synthetic-canary checks; offline fixtures remain the default.
- **0.3.x — Local adapters:** only after an explicit adapter threat model, consent/scope records, and tested process isolation.
- **0.4.x — Instrumented agent scenarios:** observable permission boundaries and multi-turn evaluation through separately reviewed, explicitly configured adapters.
- **Later:** optional integrations only where security review, tests, and opt-in controls justify them.

Arbitrary public-target scanning, autonomous exploitation, cloud orchestration, telemetry, and security certification are not features of this release. Live endpoint evaluation is restricted to the explicitly configured chat-completions endpoint.

## License

MIT. See [LICENSE](LICENSE).


---

## Historical account closeout

**Status:** This repository is preserved as a historical source project. The PepeClaus identity was a secondary holiday-alt / holiday-gauntlet campaign identity and is retired as the active creator identity. The creator's primary public identity is [HuffmanMainNode](https://github.com/HuffmanMainNode). This fork is part of a documentation-only transition proposal; it is not a declaration that this repository has been transferred, renamed, archived, or placed under ongoing maintenance.

Repository-specific state at closeout: the project documents v0.2.0 as adding an explicitly opt-in live OpenAI-compatible endpoint adapter while retaining offline fixtures as the default. Its marker-based checks are limited and do not certify a system, establish semantic safety, or execute agent tools. The README's existing platform/CI statements describe the historical source state and should not be read as an endorsement of unsupported CI configurations.

The original PepeClaus roadmap was not fully published as planned. The current independent movement is [GateSmashers](https://github.com/HuffmanMainNode/GateSmashers); it is not represented as a direct code successor to this repository. No direct successor is designated for this repository by this notice. The original source repository remains at its existing URL unless its owner separately approves a transfer or rename. This README does not create a Git transport redirect.
