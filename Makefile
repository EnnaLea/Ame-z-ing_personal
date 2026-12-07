.PHONY: install run debug clean lint lint-strict build

PYTHON  := python3
CONFIG  ?= config.txt

install:
		pip install -r requirements.txt

run:
		$(PYTHON) a_maze_ing.py $(CONFIG)

debug:
		python3 -m pdb a_maze_ing.py config.txt

clean:
		rm -rf __pycache__ mazegen/__pycache__ .mypy_cache build dist *.egg-info
		rm -f maze.txt

lint:
		flake8 .
		mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
		flake8 .
		mypy . --strict

build:
		python3 -m build -w