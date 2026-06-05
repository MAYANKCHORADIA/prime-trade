"""
Binance Futures Testnet client initialisation.
"""

import os

from dotenv import load_dotenv
from binance.client import Client

from bot.logging_config import logger


def get_binance_client() -> Client:
    """Load API credentials from the environment and return a configured
    Binance Client pointed at the Futures **testnet**.

    Environment variables required:
        BINANCE_API_KEY
        BINANCE_API_SECRET

    Raises:
        ValueError: If either key is missing from the environment.

    Returns:
        A ``binance.client.Client`` instance with ``testnet=True``.
    """
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.critical("BINANCE_API_KEY or BINANCE_API_SECRET is missing from environment variables.")
        raise ValueError("BINANCE_API_KEY or BINANCE_API_SECRET is missing. Check your .env file.")

    client = Client(api_key, api_secret, testnet=True)
    logger.info("Binance Futures Testnet client initialised successfully.")
    return client
