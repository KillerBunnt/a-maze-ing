PYTHON = python3
VENV = .venv

install:
	@echo "Installing dependencies..."
	$(PYTHON) -m pip install -e ".[dev]"

venv:
	@echo "Creating virtual environment..."
	$(PYTHON) -m venv $(VENV)
	@echo "Virtual environment created in $(VENV)"
	@echo "Activate it with: source $(VENV)/bin/activate"

run:
	@echo "Generating the maze and finding the shortest path..."
	$(PYTHON) a_maze_ing.py config.txt

debug:
	@echo "Enable debug mode..."
	$(PYTHON) -m pdb a_maze_ing.py config.txt

clean:
	@echo "Cleaning files..."
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache build dist *.egg-info

lint:
	$(PYTHON) -m flake8 mazegen a_maze_ing.py
	$(PYTHON) -m mypy mazegen a_maze_ing.py --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 mazegen a_maze_ing.py
	$(PYTHON) -m mypy mazegen a_maze_ing.py --strict

build:
	@echo "Building packages..."
	$(PYTHON) -m build

.PHONY: install venv run debug clean lint lint-strict build
