# Development and platform support

## Supported environments

- Linux: primary development and CI environment; Ubuntu GitHub-hosted runners.
- macOS: supported on GitHub-hosted macOS runners.
- Windows: supported on GitHub-hosted Windows runners and PowerShell.
- Python: 3.10 through 3.13.
- Runtime dependencies: none; the package uses the Python standard library.

The CLI is a standard Python console script installed by pip. It does not require a particular IDE, shell, container runtime, or editor.

## Editors and IDEs

The repository is plain Python and JSON. It works with VS Code, PyCharm, IntelliJ IDEA with Python support, Vim/Neovim, Emacs, and other editors that support Python. No proprietary editor extension is required.

VS Code users can install the recommended Python and Ruff extensions listed in `.vscode/extensions.json`. PyCharm users can open the repository root and configure the project interpreter to the virtual environment.

## Linux setup

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
osl --version
pytest
```

On Fedora use `sudo dnf install python3 python3-pip`; on Arch Linux use `sudo pacman -S python python-pip`. Package names can vary by distribution release.

## Windows PowerShell setup

```powershell
py -3 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
osl --version
pytest
```

If local execution policy blocks activation, use the environment's Python executable directly: `.venv\\Scripts\\python.exe -m pip install -e ".[dev]"`.

## macOS setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
osl --version
pytest
```

## Build and install a wheel

```bash
python -m pip install build
python -m build
python -m pip install --force-reinstall dist/open_security_lab-0.1.0-py3-none-any.whl
osl --version
```

The wheel is pure Python. Build artifacts are written to `dist/` and should not be committed.

## Editor configuration

- `.editorconfig` standardizes UTF-8, LF endings, indentation, and trailing whitespace.
- `.vscode/settings.json` provides optional workspace defaults.
- `.pre-commit-config.yaml` provides optional local lint and hygiene hooks.
- `Makefile` offers common targets where GNU Make is available. These are conveniences, not requirements.
