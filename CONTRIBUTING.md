# Contributing

Thanks for considering a contribution. Keep changes narrow, testable, and consistent with the project's offline-first design.

## Before opening a pull request

1. Open an issue describing the problem or proposed change.
2. Confirm the change does not silently introduce network access, external services, telemetry, or execution of suite content.
3. Add or update tests for behavior and failure cases.
4. Update user-facing documentation and the changelog when behavior changes.
5. Run the checks below on your local platform.

## Development setup

Python 3.10 or newer is required.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
pytest
python -m build
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`. The project is tested on Linux, macOS, and Windows.

## Pull request expectations

- Explain the user-visible behavior and the reason for the change.
- Include deterministic tests; do not rely on live services.
- Keep dependencies minimal and justify each new runtime dependency.
- Do not commit secrets, personal data, private prompts, or production traces.
- Do not describe fixture checks as proof that a model or system is secure.
- Preserve supported Python versions and cross-platform behavior.

## Security issues

Do not open a public issue containing exploit details or sensitive data. Follow [SECURITY.md](SECURITY.md).
