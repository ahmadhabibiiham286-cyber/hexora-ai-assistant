.PHONY: install dev test lint run docker-build docker-run clean

install:
	python -m pip install .

dev:
	python -m pip install -e .
	python -m pip install -r requirements-dev.txt

test:
	python -m pytest -q

lint:
	python -m ruff check .

run:
	python main.py

docker-build:
	docker compose build

docker-run:
	docker compose run --rm hexora

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	rm -rf .pytest_cache .mypy_cache .ruff_cache build dist
