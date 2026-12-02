.PHONY: setup test test-strict smoke lint hooks setup-eval setup-train

setup:
	pip install -e ".[dev]" 2>/dev/null || pip install -e .
	@echo "Setup complete. Private files remain gitignored."

setup-eval:
	uv pip install -r requirements-eval.lock
	@echo "env-eval installed from lockfile"

setup-train:
	uv pip install -r requirements-train.lock
	@echo "env-train installed from lockfile"

smoke:
	python -m harness.runner --mode=smoke --models=all --condition=all

# Local iteration: report coverage, ratchet floor (must not decrease)
test:
	python -m pytest tests/ -q --tb=short --cov=harness --cov-fail-under=56 --cov-report=term-missing

# Standing standard #1 target (80%). Use when raising the bar; CI uses ratchet until then.
test-strict:
	python -m pytest tests/ -q --tb=short --cov=harness --cov-fail-under=80 --cov-report=term-missing

lint:
	python -c "import harness.runner, harness.adapters.base, harness.metrics.citation, harness.metrics.correctness; print('imports ok')"

hooks:
	git config core.hooksPath .githooks
	@echo "Pre-commit denylist hook enabled"
