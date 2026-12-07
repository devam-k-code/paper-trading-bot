"""Connects to Alpaca API and checks account to place orders."""

import logging
import os

from alpaca.trading.client import TradingClient
from dotenv import load_dotenv

logger = logging.getLogger(__name__)


def get_client():
    load_dotenv()
    api_key = os.getenv("ALPACA_API_KEY")
    secret_key = os.getenv("ALPACA_SECRET_KEY")
    if not api_key or not secret_key:
        logger.warning("alpaca api keys are missing from the environment")
    logger.info("creating alpaca paper trading client")
    return TradingClient(api_key, secret_key, paper=True)