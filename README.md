# Number Guessing Game

A simple number guessing game with both GUI (CustomTkinter) and text modes.

## Usage

1) Create and activate a virtual environment:

	macOS/Linux:
	- `python3 -m venv .venv`
	- `source .venv/bin/activate`

	Windows:
	- `py -m venv .venv`
	- `.\.venv\Scripts\activate`

2) Install in editable mode:

   - `pip install -e .`

3) Run the game:

- GUI (default): `number-guess`
- Text mode: `number-guess --mode text`

You can also run via module:

- `python -m number_guess --mode gui`

## Development

- Optional dev tools: `pip install -e .[dev]`
- Lint: `ruff check .`
- Test: `pytest`

