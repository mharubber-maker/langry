PYTHON ?= python3

.PHONY: lint typecheck test run

lint:
	ruff check app

typecheck:
	mypy app

test:
	$(PYTHON) -m unittest discover app/tests

run:
	uvicorn app.main:app --reload --port 8000
