"""Command-line interface entry point for AI Engineering Starter.

Parses user input, dispatches to the application logic in src.app,
and handles top-level errors. API failures are reported by the menu so
the application can continue running. main() is the application entry
point invoked by main.py.
"""

import sys

from src.app import run
from src.config import get_app_env
from src.logger import logger


def main(argv: list[str] | None = None) -> int:
    """Run the application command-line interface.

    Args:
        argv: Command-line arguments (unused, accepted for compatibility).

    Returns:
        Process exit code: ``0`` on success or ``1`` on unexpected failure.
    """
    try:
        logger.info("Starting application in %s environment", get_app_env())
        run()
    except Exception as exc:  # noqa: BLE001 - last-resort safety net
        logger.error(
            "Application failed with an unexpected error (%s)",
            type(exc).__name__,
        )
        print(
            "An unexpected error occurred. The application is shutting down.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))