"""Logging configuration for the application."""

import logging
import os

LOG_FILE = "app.log"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"


def get_log_level() -> int:
    """Read and resolve the configured logging level.

    Returns:
        The logging level constant, defaulting to ``logging.INFO``.
    """
    level_name = os.environ.get("APP_LOG_LEVEL", "INFO").strip().upper()
    level = logging.getLevelName(level_name)
    return level if isinstance(level, int) else logging.INFO


def setup_logger(name: str = "ai_engineering_starter") -> logging.Logger:
    """Configure and return a logger that writes to console and file.

    Args:
        name: Name of the logger to configure.

    Returns:
        A logger with console and, when available, file handlers.

    APP_LOG_LEVEL controls both handlers. Invalid values fall back to INFO.
    """
    logger = logging.getLogger(name)

    # Avoid adding duplicate handlers if setup_logger is called more than once.
    if logger.handlers:
        return logger

    log_level = get_log_level()
    logger.setLevel(log_level)

    formatter = logging.Formatter(LOG_FORMAT)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    try:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setLevel(log_level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except OSError:
        # If the log file cannot be created, keep logging to console only.
        logger.error("Could not open the application log file")

    return logger


logger = setup_logger(__name__)