.PHONY: install dev lint format-check test coverage build clean

install:
	python -m pip install -e .

dev:
	python -m pip install -e ".[dev]"

lint:
	ruff check .

format-check:
	ruff format --check .

test:
	pytest

coverage:
	pytest --cov=open_security_lab --cov-report=term-missing

build:
	python -m build

clean:
	rm -rf build dist .pytest_cache .ruff_cache .coverage .osl
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
