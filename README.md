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
  4. Fetch and display GitHub repository information
* Retrieves public repository details from the GitHub REST API with a
  configurable timeout
* Organized into sensible modules (config, logger, app, cli)
* Graceful handling of invalid menu input and interrupts
* Environment-based configuration and configurable logging
* Automated tests with pytest and coverage reporting
* Ruff linting for consistent, maintainable Python code

## Project Structure

```
day01-starter/
├── .gitignore          # Git ignore rules (.venv, __pycache__, etc.)
├── .env.example        # Documented safe environment variable examples
├── requirements.txt    # Runtime and development dependencies
├── pyproject.toml      # Ruff configuration
├── README.md           # This file
├── main.py             # Application entry point
└── src/
    ├── __init__.py     # Package marker
    ├── config.py       # Application constants and environment settings
    ├── logger.py       # Environment-based logging configuration
    ├── api_client.py   # GitHub REST API client and API error handling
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

Follow the on-screen menu prompts. Choose `4` to fetch repository details
(requires an internet connection), or type `3` to exit.

## Environment Variables

The application reads configuration from its process environment using
Python's standard library. `.env.example` documents safe example values;
The application does not automatically load a `.env` file. `.env` is ignored
by Git; do not commit it or put real secrets in `.env.example`.

| Variable | Default | Description |
| --- | --- | --- |
| `APP_ENV` | `development` | Application environment name, such as `development`, `testing`, or `production`. |
| `APP_LOG_LEVEL` | `INFO` | Standard logging level: `DEBUG`, `INFO`, `WARNING`, `ERROR`, or `CRITICAL`. An invalid value falls back to `INFO`. |
| `GITHUB_REPO` | `sajjadalirajar-110/ai-engineering-starter` | Public GitHub repository in `owner/repository` format. |
| `API_TIMEOUT_SECONDS` | `10` | Positive integer timeout for the GitHub API request. Invalid or non-positive values use the default. |

PowerShell example:

```powershell
$env:APP_ENV = "development"
$env:APP_LOG_LEVEL = "DEBUG"
$env:GITHUB_REPO = "sajjadalirajar-110/ai-engineering-starter"
$env:API_TIMEOUT_SECONDS = "10"
python main.py
```

`src.config` reads `APP_ENV`, `GITHUB_REPO`, and `API_TIMEOUT_SECONDS`.
`src.logger.get_log_level()` reads `APP_LOG_LEVEL`, and `setup_logger()`
applies it to the console and file handlers. The app reads these variables
directly from the process environment; `.env.example` documents values but is
not automatically loaded. No token or other secret is needed for this
public-repository request.

The menu calls the display function in `src.app`, which asks
`src.api_client` to request `https://api.github.com/repos/{owner}/{repository}`
using the configured timeout. The client maps GitHub's JSON response to a
small set of repository fields. Timeouts, connection failures, non-200
responses, and invalid JSON become safe API errors; the menu displays a
friendly message and continues.

## Error Handling

Invalid menu choices display a helpful message and return to the menu.
End-of-file and Ctrl+C exit cleanly. Unexpected application failures are
handled by `src.cli.main()`, which logs a safe error summary and returns exit
status `1`; `main.py` passes that status to the operating system. Exception
contents are not printed or logged. GitHub API errors are handled within the
menu so that an unsuccessful request does not stop the application.

## Linting and Test Coverage

From the project folder, with the virtual environment activated:

```bash
python -m ruff check .
python -m pytest --cov=src --cov=main tests/ -v
```

Ruff performs static checks for common Python errors and style issues; its
configuration, including the Python 3.12 target, is in `pyproject.toml`.
Type hints document expected types for readers and type-checking tools, but
Python does not enforce them at runtime. Runtime validation is separate: the
application explicitly checks configuration and API responses where needed.
Pytest runs behavioral tests, while pytest-cov measures which executable lines
those tests exercise; coverage is a signal for finding gaps, not proof of
correctness. Tests mock the HTTP request and never call GitHub.

## Continuous Integration

GitHub Actions runs on pushes to `main` and pull requests targeting `main`.
The workflow sets up Python 3.12, installs `requirements.txt`, runs Ruff
(`python -m ruff check .`), and runs the pytest suite with coverage
(`python -m pytest --cov=src --cov=main tests/ -v`). Tests do not require a
`.env` file or CI secrets.

## Git

The repository is configured with `.gitignore`. The virtual environment
(`.venv`), local `.kilo/` tooling, `.env`, bytecode caches (`__pycache__`,
`*.pyc`), and generated `*.log` files are excluded from version control.