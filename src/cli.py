"""Command-line interface entry point for AI Engineering Starter.

Parses user input, dispatches to the application logic in src.app,
and handles top-level errors. main() is the application entry point
invoked by main.py.
"""

import sys

from src.app import run
from src.logger import logger


def main(argv: list[str] | None = None) -> int:
    """Run the application command-line interface.

    Args:
        argv: Command-line arguments (unused, accepted for compatibility).

    Returns:
        Process exit code (0 on success).
    """
    try:
        run()
    except Exception as exc:  # noqa: BLE001 - last-resort safety net
        logger.exception("Unhandled error: %s", exc)
        print(f"An unexpected error occurred: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))