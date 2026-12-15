"""Client for retrieving public GitHub repository information."""

from urllib.parse import quote

import requests

from src.config import get_api_timeout_seconds, get_github_repo
from src.logger import logger


class GitHubAPIError(Exception):
    """A safe, user-facing error raised when the GitHub request fails."""


def get_repository_info() -> dict[str, object]:
    """Fetch and return a small summary of the configured GitHub repository.

    Returns:
        A mapping of repository field names to the values returned by GitHub.

    Raises:
        GitHubAPIError: If the request fails or GitHub returns unusable data.
    """
    repository = get_github_repo()
    parts = repository.split("/")
    if len(parts) != 2 or not all(parts):
        logger.error("GitHub repository configuration must be owner/repository")
        raise GitHubAPIError("The configured GitHub repository is invalid.")

    owner, name = parts
    url = f"https://api.github.com/repos/{quote(owner, safe='')}/{quote(name, safe='')}"

    try:
        response = requests.get(url, timeout=get_api_timeout_seconds())
    except requests.Timeout:
        logger.warning("GitHub repository request timed out")
        raise GitHubAPIError("The GitHub request timed out. Please try again.") from None
    except requests.ConnectionError:
        logger.warning("Could not connect to the GitHub API")
        raise GitHubAPIError(
            "Could not connect to GitHub. Check your internet connection and try again."
        ) from None
    except requests.RequestException:
        logger.error("GitHub repository request failed")
        raise GitHubAPIError("The GitHub request failed. Please try again.") from None

    if response.status_code != 200:
        logger.warning("GitHub API returned HTTP status %s", response.status_code)
        raise GitHubAPIError(
            f"GitHub returned an HTTP {response.status_code} response."
        )

    try:
        data = response.json()
    except ValueError:
        logger.warning("GitHub API returned invalid JSON")
        raise GitHubAPIError("GitHub returned an invalid response.") from None

    if not isinstance(data, dict):
        logger.warning("GitHub API returned an unexpected response format")
        raise GitHubAPIError("GitHub returned an invalid response.")

    return {
        "name": data.get("name"),
        "description": data.get("description"),
        "default_branch": data.get("default_branch"),
        "stars": data.get("stargazers_count"),
        "open_issues": data.get("open_issues_count"),
        "html_url": data.get("html_url"),
    }
