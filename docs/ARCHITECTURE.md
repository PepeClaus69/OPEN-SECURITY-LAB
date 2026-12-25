# Architecture

## Execution path

1. The CLI parses a command and paths using argparse.
2. `load_suite` checks the file size, decodes UTF-8 JSON, rejects duplicate object keys, validates the schema contract, and computes a canonical SHA-256 digest.
3. `run_suite` enforces case/time bounds and evaluates recorded fixtures offline. `run_live_suite` is a separate explicit command that sends eligible case inputs to one configured chat-completions endpoint.
4. The evaluator returns a case outcome plus hashes of the exact fixture input and response.
5. The runner assembles a report, writes it to a temporary sibling file, and atomically replaces the final report path.
6. Inspection, comparison, and export load the report through the CLI's report validator.

## Module boundaries

- `cli.py`: command parsing, file handling, output, and exit codes.
- `engine.py`: suite parsing/validation, canonical hashing, offline fixture predicates, and offline report creation.
- `live.py`: opt-in HTTP adapter, endpoint validation, bounded requests, response hashing, and live reports.
- `schemas/suite.schema.json`: editor/tooling schema for suite authors.
- `schemas/report.schema.json`: documented report shape.
- `tests/fixtures/`: synthetic, deterministic input data only.

## Design constraints

- Offline mode performs no network access. Only the explicit live command initializes the standard-library HTTP client.
- No plugin discovery, dynamic code loading, subprocess invocation, or shell execution.
- No runtime dependencies.
- JSON is treated as data, not executable instructions.
- Hashes identify bytes/normalized JSON; they do not authenticate the author or prove the truth of a report.
- A timeout is checked between fixture evaluations. It is not an OS-level hard execution deadline or sandbox.
- Report generation is not a secure evidence-signing mechanism.

## Extension boundary

The current live adapter is separate from the offline runner and is never selected from suite-controlled values. It requires an explicit endpoint, model and API-key environment variable; rejects redirects; requires TLS except for loopback; bounds response size and total request time; exposes no tools; and records hashes rather than raw response content. Additional adapters require separate threat models and authorization controls.
