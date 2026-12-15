"""Thin application entry point.

Invokes the CLI main() function defined in src.cli.
"""

import sys

from src.cli import main

if __name__ == "__main__":
    sys.exit(main())