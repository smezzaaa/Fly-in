.PHONY: install run debug clean lint lint-strict

install:
	python3 -m pip install pygame flake8 mypy

run:
	python3 main.py

debug:
	python3 -m pdb main.py

clean:
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +
	find . -type d -name '.mypy_cache' -prune -exec rm -rf {} +
	find . -type f \( -name '*.py[co]' -o -name '*.pyo' \) -delete

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict
