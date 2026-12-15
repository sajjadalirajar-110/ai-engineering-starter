"""Application configuration and constants."""

import sys

APP_NAME = "AI Engineering Starter"
APP_VERSION = "1.0.0"


def get_python_version() -> str:
    """Return the current Python version as a readable string."""
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


def get_full_python_version() -> str:
    """Return the full Python version string including build information."""
    return sys.version