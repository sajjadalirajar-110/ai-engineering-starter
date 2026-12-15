"""Application configuration and constants."""

import os
import sys

APP_NAME = "AI Engineering Starter"
APP_VERSION = "1.0.0"
DEFAULT_GITHUB_REPO = "sajjadalirajar-110/ai-engineering-starter"
DEFAULT_API_TIMEOUT_SECONDS = 10


def get_app_env() -> str:
    """Read the application environment setting.

    Returns:
        The configured environment, defaulting to ``development``.
    """
    return os.environ.get("APP_ENV", "development").strip() or "development"


def get_github_repo() -> str:
    """Read the GitHub repository setting.

    Returns:
        The configured repository in ``owner/repository`` format, or its default.
    """
    return (
        os.environ.get("GITHUB_REPO", DEFAULT_GITHUB_REPO).strip()
        or DEFAULT_GITHUB_REPO
    )


def get_api_timeout_seconds() -> int:
    """Read the GitHub API timeout setting.

    Returns:
        A positive timeout in seconds, or the default for invalid values.
    """
    try:
        timeout = int(
            os.environ.get("API_TIMEOUT_SECONDS", str(DEFAULT_API_TIMEOUT_SECONDS))
        )
    except ValueError:
        return DEFAULT_API_TIMEOUT_SECONDS
    return timeout if timeout > 0 else DEFAULT_API_TIMEOUT_SECONDS


def get_python_version() -> str:
    """Format the running Python version.

    Returns:
        The Python version in ``major.minor.micro`` format.
    """
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


def get_full_python_version() -> str:
    """Return the running interpreter's full version string.

    Returns:
        Python's version string, including build information.
    """
    return sys.version