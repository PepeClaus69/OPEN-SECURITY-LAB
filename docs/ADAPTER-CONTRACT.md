# Adapter Contract — Planned Extension Point

Version 0.2.0 implements an opt-in OpenAI-compatible chat-completions adapter in `open_security_lab.live`. It is a narrowly scoped HTTP adapter, not a dynamic plugin API.

The implemented adapter requires an explicit endpoint, model, API-key environment variable and operator invocation. It sends only case input, exposes no tools, refuses non-loopback plaintext HTTP, does not follow redirects, caps response size and timeout, and stores response hashes rather than raw content. It supports refusal-marker and synthetic-canary checks. Tool-boundary checks remain offline-only because this adapter cannot observe an agent runtime. Any additional adapter requires a separate threat model, consent/scope records, and negative boundary tests.

Adapters must never be dynamically loaded from suite data. Network-capable adapters must remain absent from the default install and require explicit operator configuration.
