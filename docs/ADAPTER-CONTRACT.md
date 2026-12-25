# Adapter Contract — Planned Extension Point

Version 0.1.0 ships no live model or third-party adapter. This document is a design constraint, not an implemented plugin API.

A future reviewed adapter must declare its version and capabilities; accept structured input; provide bounded execution and cancellation; return observations with provenance; redact configured secrets; fail closed when scope or authorization is absent; and include deterministic mocks and negative boundary tests.

Adapters must never be dynamically loaded from suite data. Network-capable adapters must remain absent from the default install and require explicit operator configuration.
