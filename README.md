AI Engineering Starter
====================

A beginner-friendly, professionally structured Python command-line
application that demonstrates functions, modules, error handling,
logging, and automated tests with pytest.

## Features

* Displays the application name and current Python version
* Interactive menu:
  1. Show application information
  2. Show a welcome message
  3. Exit
* Organized into sensible modules (config, logger, app, cli)
* Basic error handling and logging
* Automated tests with pytest

## Project Structure

```
day01-starter/
├── .gitignore          # Git ignore rules (.venv, __pycache__, etc.)
├── requirements.txt    # Python dependencies (pytest)
├── README.md           # This file
├── main.py             # Application entry point
└── src/
    ├── __init__.py     # Package marker
    ├── config.py       # Application constants (name, version)
    ├── logger.py       # Logging configuration
    ├── app.py          # Core application logic
    └── cli.py          # Command-line interface and menu loop
└── tests/
    ├── __init__.py     # Test package marker
    └── test_app.py     # pytest tests
```

## Prerequisites

* Python 3.8 or later
* `pip` (usually bundled with Python)

## Setup

1. Open a terminal in the project folder (`day01-starter`).

2. (Recommended) Create and activate a virtual environment:

   Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

From the project folder, with the virtual environment activated:

   ```bash
   python main.py
   ```

Or run the module directly:

   ```bash
   python -m src.cli
   ```

Follow the on-screen menu prompts. Type `3` to exit.

## Running the Tests

From the project folder, with the virtual environment activated:

   ```bash
   python -m pytest tests/ -v
   ```

Or:

   ```bash
   pytest -v
   ```

All tests should pass.

## Git

The repository is configured with `.gitignore`. The virtual environment
(`.venv`), bytecode caches (`__pycache__`, `*.pyc`), and generated logs
are excluded from version control.