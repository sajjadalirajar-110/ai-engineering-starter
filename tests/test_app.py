"""Tests for the AI Engineering Starter application logic.

Run with:  python -m pytest tests/ -v
"""

import logging

from src.app import get_menu_options, run, show_app_info, show_welcome
from src.cli import main
from src.config import APP_NAME, get_app_env, get_python_version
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
    """The menu must offer exactly three options."""
    assert len(get_menu_options()) == 3


def test_invalid_menu_input_is_reported_and_menu_continues(monkeypatch, capsys):
    """An invalid choice is reported without stopping the menu."""
    choices = iter(("not-a-choice", "3"))
    monkeypatch.setattr("builtins.input", lambda: next(choices))

    run()

    output = capsys.readouterr().out
    assert "Invalid option. Please choose 1, 2, or 3." in output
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