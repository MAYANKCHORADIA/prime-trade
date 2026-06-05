"""
Logging configuration for the trading bot.

Outputs logs to both console (stdout) and a file (bot.log).
Other modules should import `logger` from this module:

    from bot.logging_config import logger
    logger.info("Bot started")
"""

import logging
import sys

# ---------------------------------------------------------------------------
# Formatter – shared by every handler
# ---------------------------------------------------------------------------
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
formatter = logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT)

# ---------------------------------------------------------------------------
# Console handler – writes to stdout
# ---------------------------------------------------------------------------
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

# ---------------------------------------------------------------------------
# File handler – writes to bot.log
# ---------------------------------------------------------------------------
file_handler = logging.FileHandler("bot.log", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)

# ---------------------------------------------------------------------------
# Logger – the single configured logger other modules should import
# ---------------------------------------------------------------------------
logger = logging.getLogger("primetrade")
logger.setLevel(logging.DEBUG)
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# Prevent log messages from propagating to the root logger (avoids duplicates)
logger.propagate = False
