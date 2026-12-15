"""Logging configuration for the application."""

import logging
import os

LOG_FILE = "app.log"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_LEVEL = logging.DEBUG


def setup_logger(name: str = "ai_engineering_starter") -> logging.Logger:
    """Configure and return a logger that writes to console and file.

    The console handler shows INFO and above so normal usage stays
    readable. The file handler captures DEBUG and above for troubleshooting.
    """
    logger = logging.getLogger(name)

    # Avoid adding duplicate handlers if setup_logger is called more than once.
    if logger.handlers:
        return logger

    logger.setLevel(LOG_LEVEL)

    formatter = logging.Formatter(LOG_FORMAT)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    try:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except OSError as exc:
        # If the log file cannot be created, keep logging to console only.
        logger.error("Could not open log file %s: %s", LOG_FILE, exc)

    return logger


logger = setup_logger(__name__)