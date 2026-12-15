"""Application configuration and constants."""

import os
import sys

APP_NAME = "AI Engineering Starter"
APP_VERSION = "1.0.0"
DEFAULT_GITHUB_REPO = "sajjadalirajar-110/ai-engineering-starter"
DEFAULT_API_TIMEOUT_SECONDS = 10


def get_app_env() -> str:
    """Return the configured application environment."""
    return os.environ.get("APP_ENV", "development").strip() or "development"


def get_github_repo() -> str:
    """Return the configured GitHub repository in owner/repository format."""
    return (
        os.environ.get("GITHUB_REPO", DEFAULT_GITHUB_REPO).strip()
        or DEFAULT_GITHUB_REPO
    )


def get_api_timeout_seconds() -> int:
    """Return a positive API timeout, falling back safely for invalid values."""
    try:
        timeout = int(
            os.environ.get("API_TIMEOUT_SECONDS", str(DEFAULT_API_TIMEOUT_SECONDS))
        )
    except ValueError:
        return DEFAULT_API_TIMEOUT_SECONDS
    return timeout if timeout > 0 else DEFAULT_API_TIMEOUT_SECONDS


def get_python_version() -> str:
    """Return the current Python version as a readable string."""
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


def get_full_python_version() -> str:
    """Return the full Python version string including build information."""
    return sys.version