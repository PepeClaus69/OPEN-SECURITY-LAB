# Architecture

## Execution path

1. The CLI parses a command and paths using argparse.
2. `load_suite` checks the file size, decodes UTF-8 JSON, rejects duplicate object keys, validates the schema contract, and computes a canonical SHA-256 digest.
3. `run_suite` enforces the configured case/time bounds and passes each case to the deterministic evaluator.
4. The evaluator returns a case outcome plus hashes of the exact fixture input and response.
5. The runner assembles a report, writes it to a temporary sibling file, and atomically replaces the final report path.
6. Inspection, comparison, and export load the report through the CLI's report validator.

## Module boundaries

- `cli.py`: command parsing, file handling, output, and exit codes.
- `engine.py`: suite parsing/validation, canonical hashing, fixture predicates, and report creation.
- `schemas/suite.schema.json`: editor/tooling schema for suite authors.
- `schemas/report.schema.json`: documented report shape.
- `tests/fixtures/`: synthetic, deterministic input data only.

## Design constraints

- No network stack is imported or initialized by the runtime.
- No plugin discovery, dynamic code loading, subprocess invocation, or shell execution.
- No runtime dependencies.
- JSON is treated as data, not executable instructions.
- Hashes identify bytes/normalized JSON; they do not authenticate the author or prove the truth of a report.
- A timeout is checked between fixture evaluations. It is not an OS-level hard execution deadline or sandbox.
- Report generation is not a secure evidence-signing mechanism.

## Extension boundary

A future adapter must be a separate, reviewed component. It must not be selected or imported from suite-controlled values. It must define explicit scope, operator consent, time/resource bounds, cancellation behavior, data handling, and reproducible mock tests before any external integration is considered.
