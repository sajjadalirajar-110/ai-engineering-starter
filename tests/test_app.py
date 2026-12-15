"""Tests for the AI Engineering Starter application logic.

Run with:  python -m pytest tests/ -v
"""

import logging
import runpy
from pathlib import Path
from unittest.mock import Mock, patch

import pytest
import requests

from src.api_client import GitHubAPIError, get_repository_info
from src.app import get_menu_options, run, show_app_info, show_welcome
from src.cli import main
from src.config import (
    APP_NAME,
    get_api_timeout_seconds,
    get_app_env,
    get_github_repo,
    get_python_version,
)
from src.logger import get_log_level, setup_logger


def test_show_app_info_contains_app_name():
    """show_app_info() must mention the application name."""
    info = show_app_info()
    assert APP_NAME in info


def test_show_app_info_contains_python_version():
    """show_app_info() must mention the running Python version."""
    info = show_app_info()
    assert get_python_version() in info


def test_show_welcome_contains_app_name():
    """show_welcome() must mention the application name."""
    message = show_welcome()
    assert APP_NAME in message


def test_show_welcome_is_non_empty():
    """show_welcome() must return a non-empty string."""
    message = show_welcome()
    assert isinstance(message, str)
    assert len(message) > 0


def test_get_menu_options_contains_exit():
    """The menu must provide an exit option."""
    options = dict(get_menu_options())
    assert "3" in options
    assert "Exit" in options["3"]


def test_menu_option_count():
    """The menu must offer all four application options."""
    assert len(get_menu_options()) == 4
    assert "GitHub repository" in dict(get_menu_options())["4"]


def test_invalid_menu_input_is_reported_and_menu_continues(monkeypatch, capsys):
    """An invalid choice is reported without stopping the menu."""
    choices = iter(("not-a-choice", "3"))
    monkeypatch.setattr("builtins.input", lambda: next(choices))

    run()

    output = capsys.readouterr().out
    assert "Invalid option. Please choose 1, 2, 3, or 4." in output
    assert "Exiting. Goodbye!" in output


def test_github_repo_defaults_and_uses_environment_variable(monkeypatch):
    """GITHUB_REPO has a safe default and can be overridden."""
    monkeypatch.delenv("GITHUB_REPO", raising=False)
    assert get_github_repo() == "sajjadalirajar-110/ai-engineering-starter"

    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    assert get_github_repo() == "octocat/Hello-World"


def test_api_timeout_defaults_and_rejects_invalid_values(monkeypatch):
    """API_TIMEOUT_SECONDS is positive and falls back safely."""
    monkeypatch.delenv("API_TIMEOUT_SECONDS", raising=False)
    assert get_api_timeout_seconds() == 10

    monkeypatch.setenv("API_TIMEOUT_SECONDS", "invalid")
    assert get_api_timeout_seconds() == 10
    monkeypatch.setenv("API_TIMEOUT_SECONDS", "0")
    assert get_api_timeout_seconds() == 10
    monkeypatch.setenv("API_TIMEOUT_SECONDS", "25")
    assert get_api_timeout_seconds() == 25


def test_get_repository_info_returns_selected_fields(monkeypatch):
    """Successful responses are reduced to the documented repository fields."""
    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    monkeypatch.setenv("API_TIMEOUT_SECONDS", "4")
    response = Mock(
        status_code=200,
        json=Mock(
            return_value={
                "name": "Hello-World",
                "description": "A test repository",
                "default_branch": "main",
                "stargazers_count": 123,
                "open_issues_count": 7,
                "html_url": "https://github.com/octocat/Hello-World",
                "private": False,
            }
        ),
    )
    with patch("src.api_client.requests.get", return_value=response) as get:
        info = get_repository_info()

    assert info == {
        "name": "Hello-World",
        "description": "A test repository",
        "default_branch": "main",
        "stars": 123,
        "open_issues": 7,
        "html_url": "https://github.com/octocat/Hello-World",
    }
    get.assert_called_once_with(
        "https://api.github.com/repos/octocat/Hello-World", timeout=4
    )


def test_get_repository_info_handles_http_error(monkeypatch):
    """Non-200 responses raise a safe, user-facing API error."""
    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    with (
        patch("src.api_client.requests.get", return_value=Mock(status_code=404)),
        pytest.raises(GitHubAPIError, match="HTTP 404"),
    ):
        get_repository_info()


def test_get_repository_info_rejects_invalid_repository_setting(monkeypatch):
    """Malformed repository configuration is rejected before making a request."""
    monkeypatch.setenv("GITHUB_REPO", "not-a-repository")

    with (
        patch("src.api_client.requests.get") as get,
        pytest.raises(GitHubAPIError, match="configured GitHub repository is invalid"),
    ):
        get_repository_info()

    get.assert_not_called()


@pytest.mark.parametrize(
    "error",
    [requests.Timeout, requests.ConnectionError],
)
def test_get_repository_info_handles_network_errors(monkeypatch, error):
    """Timeouts and connection failures are translated without leaking details."""
    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    with patch(
        "src.api_client.requests.get",
        side_effect=error("sensitive connection detail"),
    ), pytest.raises(GitHubAPIError) as raised:
        get_repository_info()

    assert "sensitive connection detail" not in str(raised.value)


def test_get_repository_info_handles_invalid_json(monkeypatch):
    """Invalid JSON is reported as an API response error."""
    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    response = Mock(status_code=200)
    response.json.side_effect = ValueError("invalid JSON")
    with (
        patch("src.api_client.requests.get", return_value=response),
        pytest.raises(GitHubAPIError, match="invalid response"),
    ):
        get_repository_info()


def test_get_repository_info_rejects_non_object_json(monkeypatch):
    """A JSON response with the wrong top-level shape is rejected."""
    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    response = Mock(status_code=200, json=Mock(return_value=[]))
    with (
        patch("src.api_client.requests.get", return_value=response),
        pytest.raises(GitHubAPIError, match="invalid response"),
    ):
        get_repository_info()


def test_github_menu_option_displays_info_and_keeps_running(monkeypatch, capsys):
    """The new menu option displays fetched data and returns to the menu."""
    monkeypatch.setenv("GITHUB_REPO", "octocat/Hello-World")
    response = Mock(
        status_code=200,
        json=Mock(
            return_value={
                "name": "Hello-World",
                "description": "A test repository",
                "default_branch": "main",
                "stargazers_count": 123,
                "open_issues_count": 7,
                "html_url": "https://github.com/octocat/Hello-World",
            }
        ),
    )
    choices = iter(("4", "3"))
    monkeypatch.setattr("builtins.input", lambda: next(choices))
    with patch("src.api_client.requests.get", return_value=response):
        run()

    output = capsys.readouterr().out
    assert "Repository:    Hello-World" in output
    assert "Stars:         123" in output
    assert "Exiting. Goodbye!" in output
    assert output.count("Main Menu:") == 2


def test_github_menu_option_reports_api_error_and_keeps_running(monkeypatch, capsys):
    """API failures are friendly and do not terminate the menu."""
    choices = iter(("4", "3"))
    monkeypatch.setattr("builtins.input", lambda: next(choices))
    with patch(
        "src.api_client.requests.get",
        side_effect=requests.Timeout,
    ):
        run()

    output = capsys.readouterr().out
    assert "Could not fetch GitHub repository information" in output
    assert "timed out" in output
    assert "Exiting. Goodbye!" in output


def test_app_env_defaults_to_development(monkeypatch):
    """APP_ENV has a safe development default."""
    monkeypatch.delenv("APP_ENV", raising=False)

    assert get_app_env() == "development"


def test_app_env_uses_environment_variable(monkeypatch):
    """APP_ENV reflects the configured environment."""
    monkeypatch.setenv("APP_ENV", "testing")

    assert get_app_env() == "testing"


def test_log_level_defaults_to_info(monkeypatch):
    """APP_LOG_LEVEL has a safe INFO default."""
    monkeypatch.delenv("APP_LOG_LEVEL", raising=False)

    assert get_log_level() == logging.INFO


def test_log_level_uses_environment_variable(monkeypatch):
    """APP_LOG_LEVEL configures the logger level."""
    monkeypatch.setenv("APP_LOG_LEVEL", "DEBUG")
    configured_logger = setup_logger("test_app_configured_log_level")

    try:
        assert get_log_level() == logging.DEBUG
        assert configured_logger.level == logging.DEBUG
    finally:
        for handler in configured_logger.handlers[:]:
            configured_logger.removeHandler(handler)
            handler.close()


def test_invalid_log_level_falls_back_to_info(monkeypatch):
    """An unsupported APP_LOG_LEVEL does not break startup."""
    monkeypatch.setenv("APP_LOG_LEVEL", "not-a-level")

    assert get_log_level() == logging.INFO


def test_main_returns_nonzero_without_logging_exception_contents(
    monkeypatch, caplog, capsys
):
    """Unexpected failures are logged safely and return a failure status."""
    caplog.set_level(logging.ERROR, logger="src.cli")

    def fail_run():
        raise RuntimeError("sensitive exception detail")

    monkeypatch.setattr("src.cli.run", fail_run)

    assert main() == 1
    assert "RuntimeError" in caplog.text
    assert "sensitive exception detail" not in caplog.text
    assert "unexpected error" in capsys.readouterr().err


def test_main_returns_zero_after_successful_run(monkeypatch):
    """Successful CLI startup runs the app and returns a zero exit status."""
    monkeypatch.setattr("src.cli.run", Mock())

    assert main() == 0


def test_main_entry_point_passes_exit_code_to_system(monkeypatch):
    """The executable entry point forwards the CLI's exit code to Python."""
    monkeypatch.setattr("src.cli.main", lambda: 7)
    entry_point = Path(__file__).parents[1] / "main.py"

    with patch("sys.exit") as exit_process:
        runpy.run_path(str(entry_point), run_name="__main__")

    exit_process.assert_called_once_with(7)