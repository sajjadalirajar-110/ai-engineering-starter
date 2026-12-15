"""Application configuration and constants."""

import os
import sys

APP_NAME = "AI Engineering Starter"
APP_VERSION = "1.0.0"


def get_app_env() -> str:
    """Return the configured application environment."""
    return os.environ.get("APP_ENV", "development").strip() or "development"


def get_python_version() -> str:
    """Return the current Python version as a readable string."""
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


def get_full_python_version() -> str:
    """Return the full Python version string including build information."""
    return sys.version