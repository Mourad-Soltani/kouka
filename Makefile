.PHONY: setup test smoke

setup:
	pip install -e .
	@echo "Setup complete. Private files remain gitignored."

smoke:
	python -m harness.runner --evalset=public_dev --models=gpt5 --condition=c1

test:
	pytest tests/ -q
