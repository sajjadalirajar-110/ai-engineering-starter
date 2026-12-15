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
* Graceful handling of invalid menu input and interrupts
* Environment-based configuration and configurable logging
* Automated tests with pytest

## Project Structure

```
day01-starter/
├── .gitignore          # Git ignore rules (.venv, __pycache__, etc.)
├── .env.example        # Documented safe environment variable examples
├── requirements.txt    # Python dependencies (pytest)
├── README.md           # This file
├── main.py             # Application entry point
└── src/
    ├── __init__.py     # Package marker
    ├── config.py       # Application constants and environment settings
    ├── logger.py       # Environment-based logging configuration
    ├── app.py          # Core application logic
    └── cli.py          # Command-line interface and menu loop
└── tests/
    ├── __init__.py     # Test package marker
    └── test_app.py     # pytest tests
```

## Prerequisites

* Python 3.10 or later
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

## Environment Variables

The application reads configuration from its process environment using
Python's standard library. `.env.example` documents safe example values;
The application does not automatically load a `.env` file. `.env` is ignored
by Git; do not commit it or put real secrets in `.env.example`.

| Variable | Default | Description |
| --- | --- | --- |
| `APP_ENV` | `development` | Application environment name, such as `development`, `testing`, or `production`. |
| `APP_LOG_LEVEL` | `INFO` | Standard logging level: `DEBUG`, `INFO`, `WARNING`, `ERROR`, or `CRITICAL`. An invalid value falls back to `INFO`. |

PowerShell example:

```powershell
$env:APP_ENV = "development"
$env:APP_LOG_LEVEL = "DEBUG"
python main.py
```

`src.config.get_app_env()` reads `APP_ENV`. `src.logger.get_log_level()` reads
`APP_LOG_LEVEL`, and `setup_logger()` applies it to the console and file
handlers. The CLI logs the configured environment at startup; configuration
values are not secrets and no secret values are logged.

## Error Handling

Invalid menu choices display a helpful message and return to the menu.
End-of-file and Ctrl+C exit cleanly. Unexpected application failures are
handled by `src.cli.main()`, which logs a safe error summary and returns exit
status `1`; `main.py` passes that status to the operating system. Exception
contents are not printed or logged.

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