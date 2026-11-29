.PHONY: setup test smoke lint

setup:
	pip install -e ".[dev]" 2>/dev/null || pip install -e .
	@echo "Setup complete. Private files remain gitignored."

smoke:
	python -m harness.runner --evalset=placeholder --models=m1 --condition=c1

test:
	python -m pytest tests/ -q --tb=short

lint:
	python -c "import harness.runner, harness.adapters.base, harness.metrics.citation, harness.metrics.correctness; print('imports ok')"

hooks:
	git config core.hooksPath .githooks
	@echo "Pre-commit denylist hook enabled"
