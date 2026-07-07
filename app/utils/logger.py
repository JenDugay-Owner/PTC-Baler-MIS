"""
Central logging configuration.
"""

import logging

from app.config.settings import LOG_FILE
from app.config.settings import LOG_LEVEL


def setup_logger() -> logging.Logger:
    """
    Configure the application logger.
    """

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_FILE,
        level=getattr(logging, LOG_LEVEL),
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )

    return logging.getLogger("PBO-MIS")