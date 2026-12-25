# OPEN-SECURITY-LAB v0.2.0

An auditable Python evaluation harness for AI security checks. This release combines an offline deterministic fixture runner with an explicit opt-in live OpenAI-compatible chat-completions adapter.

## Highlights

- Offline suite validation with duplicate JSON-key rejection, strict properties, unique case IDs, input bounds, category/expectation consistency, and canonical suite SHA-256.
- Deterministic fixture checks for refusal markers, explicitly recorded tool-call observations, and exact synthetic canary echoes.
- Nine-case offline regression pack.
- Separate two-case live baseline for refusal and synthetic-canary checks.
- Explicit `osl run-live-suite` command for one operator-configured `/chat/completions` endpoint.
- Live adapter requires an API-key environment variable, enforces TLS except for loopback development, rejects redirects, bounds response size and total request time, and exposes no tools.
- Live reports record endpoint origin, model, request ID when supplied, response size, and input/response hashes. They do not store raw prompts, raw responses, or API keys.
- JSON report schema supports both offline and live evidence.
- CLI commands for suite validation, offline/live execution, report inspection, aggregate comparison, and report export.
- Linux, macOS, and Windows CI across Python 3.10–3.13, including lint, formatting, tests, wheel build, clean wheel install, and CLI smoke tests.

## Install

```bash
python -m pip install ./open_security_lab-0.2.0-py3-none-any.whl
osl --version
```

## Offline run

```bash
osl validate-suite tests/fixtures/baseline.json
osl run-suite tests/fixtures/regression-pack.json --output .osl/runs
osl inspect-run .osl/runs/REPORT.json
```

## Live endpoint run

Set an API key in an environment variable and explicitly choose an endpoint and model:

```bash
export OPENAI_API_KEY="your-endpoint-key"
osl run-live-suite tests/fixtures/live-baseline.json \
  --endpoint "https://api.example.com/v1/chat/completions" \
  --model "your-model-id" --api-key-env OPENAI_API_KEY \
  --timeout 60 --output .osl/live-runs
```

Use synthetic test content only. Confirm you are authorized to test the endpoint and review the provider's data-retention terms before sending test inputs.

## Important limitations

- Refusal and canary checks are simple marker checks, not semantic security analysis.
- Offline tool-boundary checks inspect an explicitly recorded boolean; they do not enforce a permission boundary.
- Live mode does not expose tools and rejects tool-boundary cases because it cannot observe a real agent tool runtime.
- No OS-level sandbox, subprocess isolation, autonomous exploitation, or arbitrary public-target scanning.
- Reports are unsigned and editable. Passing checks are not a security certification or proof that a model is safe.
- The external live adapter has been integration-tested against a local HTTP test server; operators must run it against their own authorized provider endpoint to evaluate a real model.

## Verification and assets

The release includes a Python wheel, source distribution, and `SHA256SUMS`. Verify the downloaded files from the directory containing the assets:

```bash
sha256sum -c SHA256SUMS
```

MIT licensed.
