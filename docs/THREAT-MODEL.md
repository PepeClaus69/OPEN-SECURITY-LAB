# Threat Model

## Assets
- Integrity of suite definitions and run reports.
- Confidentiality of local fixtures and operator environment.
- Trustworthiness of evaluation outcomes.

## Trust boundaries
- Suite JSON is untrusted data and parsed only as data.
- Fixture strings are never evaluated, imported, interpolated into shell commands, or executed.
- Future adapter code is executable software and requires separate review.
- Reports are evidence artifacts, not proof of model safety.

## Threats and controls
| Threat | Control in 0.1.0 |
|---|---|
| Malformed or oversized suite | 2 MB limit, case and field bounds, strict validation |
| Duplicate/ambiguous cases | Unique IDs and enumerated categories/expectations |
| Payload execution | No shell, eval, dynamic imports, or payload interpreter |
| External contact | No network client exists in this release |
| Run hangs | Wall-clock budget checked between deterministic cases |
| Report corruption | Temporary file followed by atomic replace |
| Misleading claims | Reports include execution mode and limitations |

## Residual risks
- This version does not provide OS-level resource isolation.
- In-process extensions are not supported.
- Marker-based checks can produce false positives and false negatives.
- Reports are unsigned and editable.

This release evaluates synthetic fixtures only; it does not test public systems, execute payloads, connect to live models, or certify safety.
