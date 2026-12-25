# Changelog

All notable changes are documented here. Dates reflect release publication only when a release exists.

## Unreleased

- Added local-first synthetic fixture runner and the osl command-line interface.
- Added strict suite validation, duplicate JSON-key rejection, size bounds, and deterministic evidence hashes.
- Added baseline prompt-injection, tool-boundary, and synthetic sensitive-data fixtures.
- Added JSON reports, report inspection/comparison/export commands, threat model, safety policy, adapter contract, and security reporting guidance.
- Added Python 3.10–3.12 CI and tag-driven source/wheel release packaging.
- No published release yet.


## Unreleased — target 0.2.0

### Added
- Explicit opt-in OpenAI-compatible chat-completions adapter for live refusal-marker and synthetic-canary checks.
- Endpoint validation, TLS enforcement for non-loopback hosts, redirect refusal, response-size bounds, request timeouts, and API-key environment-variable handling.
- Live reports store prompt/response hashes and request IDs, not raw prompts, raw responses, or API keys.

### Limitations
- Live mode does not expose tools and rejects tool-boundary cases; it cannot observe agent tool execution.
- Marker checks are not semantic security analysis or certification.
- Operator must authorize endpoint testing and use synthetic data.
