"""Tests for the AI Engineering Starter application logic.

Run with:  python -m pytest tests/ -v
"""

from src.app import get_menu_options, show_app_info, show_welcome
from src.config import APP_NAME, get_python_version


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