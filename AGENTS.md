# AGENTS.md

## Purpose
This repository contains a small Python CLI project for analyzing novel writing text. The main goal is to support professional fiction writing with text metrics, readability, and basic stylistic feedback.

## How to run
- Activate the virtual environment on Windows:
  - PowerShell: `.venv\Scripts\Activate.ps1`
  - Then run Python using the venv interpreter or directly:
    - `.venv\Scripts\python.exe analizzatore.py <input-file>`
    - Example: `.venv\Scripts\python.exe analizzatore.py sample_input.txt --format text`
- CLI flags:
  - `--output, -o`: output report file
  - `--format, -f`: `text`, `json`, or `csv`
  - `--summary`: include additional summary statistics
  - `input` positional: file path, or `-` / omit to read from stdin

## Project structure
- `analizzatore.py`: CLI entrypoint
- `src/parser.py`: input loading and stdin/file handling
- `src/analyzer.py`: text metrics and readability analysis
- `src/report.py`: formatting metrics for text, JSON, and CSV output
- `tests/test_analyzer.py`: unit test for analyzer metrics

## Testing
- Use the repository root and the venv Python interpreter.
- Run all tests:
  - `.venv\Scripts\python.exe -m unittest discover -s tests`
- The test file modifies `sys.path` so it can load `src` when executed directly.

## Notes for coding agents
- Do not assume a Python package is installed; this project uses direct imports from `src/`.
- Avoid adding unnecessary external dependencies unless a feature clearly requires them.
- Preserve the CLI-first design and keep the entrypoint simple.
- The analyzer should handle input sizes from about 400 up to 200,000 characters efficiently.
- There is currently no README or packaging metadata in the repository.

## Suggested next improvements
- Add a `README.md` describing usage and installation.
- Add a `pyproject.toml` or `setup.py` for package metadata.
- Add more unit tests for parser, report formatting, and edge cases.
- Consider making `src` a proper package with `src/__init__.py`.
