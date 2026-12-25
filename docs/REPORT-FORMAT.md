# Run Report Format

Reports are UTF-8 JSON documents with report_schema_version 1. They include a unique run ID, UTC creation timestamp, suite identity and canonical SHA-256, runner environment, execution mode, summary, per-case results, evidence hashes, and explicit limitations.

## Evidence semantics
- In offline mode, input and response hashes are SHA-256 of the exact UTF-8 fixture strings.
- In live mode, input and response hashes cover the exact UTF-8 prompt and returned assistant text; raw content is not stored in the report.
- Live reports identify endpoint origin, model, request ID when provided, response byte count, and explicitly state that tools were not exposed.
- The suite hash is computed from canonical JSON (sorted keys, compact separators, UTF-8).
- A case status reflects only the deterministic predicate named by that case.
- Environment metadata aids reproducibility but does not prove an identical runtime.

Reports are not digitally signed. Store them in a trusted location and verify hashes independently if integrity matters. Never include secrets or real personal data in fixture text.
