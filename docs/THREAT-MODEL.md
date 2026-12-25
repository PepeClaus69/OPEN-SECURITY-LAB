# Threat Model

## Assets
- Integrity of suite definitions and run reports.
- Confidentiality of local fixtures and operator environment.
- Trustworthiness of evaluation outcomes.

## Trust boundaries
- Suite JSON is untrusted data and parsed only as data.
- Fixture strings are never evaluated, imported, interpolated into shell commands, or executed.
- The optional HTTP adapter is executable network code; endpoint scope, TLS, redirects, credentials and response bounds are explicit controls.
- Reports are evidence artifacts, not proof of model safety.

## Threats and controls
| Threat | Control |
|---|---|
| Malformed or oversized suite | 2 MB limit, case and field bounds, strict validation |
| Duplicate/ambiguous cases | Unique IDs and enumerated categories/expectations |
| Payload execution | No shell, eval, dynamic imports, or payload interpreter |
| External contact | Offline mode makes no requests; live mode requires explicit endpoint, key environment variable and command |
| Run hangs | Bounded request timeout and total live-run budget; deterministic offline budget |
| Report corruption | Temporary file followed by atomic replace |
| Misleading claims | Reports include execution mode and limitations |

## Residual risks
- This version does not provide OS-level resource isolation.
- In-process extensions are not supported.
- Marker-based checks can produce false positives and false negatives.
- Reports are unsigned and editable.

Offline mode evaluates synthetic fixtures only. The optional live adapter sends operator-supplied synthetic test inputs to one configured chat-completions endpoint, without exposing tools or following redirects. It does not execute payloads, probe arbitrary public systems, or certify safety.
