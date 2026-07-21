"""
Centralized logging configuration for the trading bot.

All modules import `get_logger` to write to the same log file,
keeping request/response/error logs in one place for review.
"""

import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_FILE = LOG_DIR / "trading_bot.log"


def get_logger(name: str = "trading_bot") -> logging.Logger:
    """Return a configured logger that writes to file and console."""
    LOG_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger(name)

    if logger.handlers:  # avoid duplicate handlers on repeated calls
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
