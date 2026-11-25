
.PHONY: install run debug clean lint lint-strict

install:
	uv sync --extra dev

run:
	uv run python pac-man.py config.json

debug:
	uv run python -m pdb pac-man.py config.json

clean:
	rm -rf .mypy_cache .pytest_cache .coverage htmlcov build dist
	find . -type d -name '*.egg-info' -prune -exec rm -rf {} +
	find . -type d -name __pycache__ -prune -exec rm -rf {} +

lint:
	uv run flake8 . --extend-exclude=.venv,.venv-build,dist,build
	uv run mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude '(^|/)(\.venv|dist|build)/'

lint-strict:
	uv run flake8 . --extend-exclude=.venv,.venv-build,dist,build
	uv run mypy . --strict --exclude '(^|/)(\.venv|\.venv-build|dist|build)/'
