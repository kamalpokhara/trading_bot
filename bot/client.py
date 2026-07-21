"""
Binance Futures Demo Trading (testnet) client wrapper.

Wraps python-binance's Client, pointed at the current Demo Trading
API base URL. Binance retired the old testnet.binancefuture.com web
UI in favor of an API-only Demo Trading environment — see README for
details.
"""

import os

from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

DEMO_BASE_URL = "https://demo-fapi.binance.com"


def get_client() -> Client:
    """Create and return a Binance Futures Demo Trading client."""
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError(
            "Missing BINANCE_API_KEY or BINANCE_API_SECRET. "
            "Check your .env file."
        )

    client = Client(api_key, api_secret, testnet=True)
    client.FUTURES_URL = DEMO_BASE_URL

    return client