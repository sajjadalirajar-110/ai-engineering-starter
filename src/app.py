"""Core application logic for AI Engineering Starter.

This module contains the business logic (information display, welcome
message, menu rendering) separated from user input/output so it can be
tested in isolation with pytest.
"""

from src.api_client import GitHubAPIError, get_repository_info
from src.config import APP_NAME, APP_VERSION, get_python_version
from src.logger import logger

MENU_OPTIONS = (
    ("1", "Show application information"),
    ("2", "Show a welcome message"),
    ("3", "Exit"),
    ("4", "Show GitHub repository information"),
)


def show_app_info() -> str:
    """Build the application name, version, and Python version summary.

    Returns:
        A formatted, multi-line application information string.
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
    """Build the application's welcome message.

    Returns:
        A friendly welcome string for the command-line interface.
    """
    message = (
        f"Welcome to {APP_NAME}!\n"
        "This is a beginner-friendly Python CLI starter project.\n"
    )
    logger.info("Displayed welcome message")
    return message


def show_github_repo_info() -> str:
    """Fetch and format the configured GitHub repository summary.

    Returns:
        A formatted, multi-line repository information string.
    """
    info = get_repository_info()
    description = info["description"] or "No description provided."
    message = (
        f"Repository:    {info['name']}\n"
        f"Description:   {description}\n"
        f"Default branch: {info['default_branch']}\n"
        f"Stars:         {info['stars']}\n"
        f"Open issues:   {info['open_issues']}\n"
        f"URL:           {info['html_url']}\n"
    )
    logger.info("Displayed GitHub repository information")
    return message


def show_menu() -> str:
    """Build the main menu prompt.

    Returns:
        The menu options and input prompt as a formatted string.
    """
    lines = ["\nMain Menu:"]
    for option, description in MENU_OPTIONS:
        lines.append(f"  {option}. {description}")
    lines.append("Select an option: ")
    return "\n".join(lines)


def get_menu_options() -> tuple[tuple[str, str], ...]:
    """Return the available menu keys and descriptions.

    Returns:
        An immutable tuple of option key and description pairs.
    """
    return MENU_OPTIONS


def run() -> None:
    """Run the interactive menu loop until the user chooses to exit.

    This function handles input and printing directly. It is kept thin
    so the underlying functions (show_app_info, show_welcome) remain
    easy to unit test.

    Returns:
        None.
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
            print(show_app_info())
        elif choice == "2":
            print(show_welcome())
        elif choice == "3":
            print("Exiting. Goodbye!")
            logger.info("Application exited via menu option 3")
            break
        elif choice == "4":
            try:
                print(show_github_repo_info())
            except GitHubAPIError as exc:
                print(f"Could not fetch GitHub repository information: {exc}")
                logger.warning(
                    "GitHub repository information could not be displayed (%s)",
                    type(exc).__name__,
                )
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")