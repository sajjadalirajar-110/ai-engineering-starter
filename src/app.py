"""Core application logic for AI Engineering Starter.

This module contains the business logic (information display, welcome
message, menu rendering) separated from user input/output so it can be
tested in isolation with pytest.
"""

from src.config import APP_NAME, APP_VERSION, get_python_version
from src.logger import logger

MENU_OPTIONS = (
    ("1", "Show application information"),
    ("2", "Show a welcome message"),
    ("3", "Exit"),
)


def show_app_info() -> str:
    """Return a formatted string with application name and Python version.

    Returns:
        A multi-line string containing the application name, version,
        and the running Python version.
    """
    python_version = get_python_version()
    info = (
        f"Application: {APP_NAME}\n"
        f"Version:     {APP_VERSION}\n"
        f"Python:      {python_version}\n"
    )
    logger.info("Displayed application information")
    return info


def show_welcome() -> str:
    """Return a welcome message.

    Returns:
        A friendly welcome string.
    """
    message = (
        f"Welcome to {APP_NAME}!\n"
        "This is a beginner-friendly Python CLI starter project.\n"
    )
    logger.info("Displayed welcome message")
    return message


def show_menu() -> str:
    """Return the main menu as a formatted string."""
    lines = ["\nMain Menu:"]
    for option, description in MENU_OPTIONS:
        lines.append(f"  {option}. {description}")
    lines.append("Select an option: ")
    return "\n".join(lines)


def get_menu_options() -> tuple:
    """Return the available menu options as a tuple of (key, description)."""
    return MENU_OPTIONS


def run() -> None:
    """Run the interactive menu loop until the user chooses to exit.

    This function handles input and printing directly. It is kept thin
    so the underlying functions (show_app_info, show_welcome) remain
    easy to unit test.
    """
    print(f"Welcome to {APP_NAME}")
    print(f"Python version: {get_python_version()}")

    while True:
        try:
            print(show_menu())
            choice = input().strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting. Goodbye!")
            logger.info("Application exited via interrupt")
            break

        if choice == "1":
            try:
                print(show_app_info())
            except Exception as exc:  # noqa: BLE001 - surface unexpected errors to user
                logger.exception("Error showing application info: %s", exc)
                print(f"Error: {exc}")
        elif choice == "2":
            try:
                print(show_welcome())
            except Exception as exc:  # noqa: BLE001 - surface unexpected errors to user
                logger.exception("Error showing welcome message: %s", exc)
                print(f"Error: {exc}")
        elif choice == "3":
            print("Exiting. Goodbye!")
            logger.info("Application exited via menu option 3")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")