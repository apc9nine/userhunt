.PHONY: install test build check clean

install:
	pip install -e ".[dev]"

test:
	pytest

build:
	rm -rf dist build
	python -m build

check: build
	twine check dist/*

clean:
	rm -rf dist build src/*.egg-info .pytest_cache
