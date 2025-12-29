import os
import time
import math
import logging
from dotenv import load_dotenv
from binance.client import Client

# =========================
# Environment Setup
# =========================

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

# =========================
# Logger Setup (FILE + CONSOLE)
# =========================

LOG_FILE = "bot.log"

def setup_logger():
    logger = logging.getLogger("BinanceBot")
    logger.setLevel(logging.INFO)

    # Prevent duplicate logs
    if logger.handlers:
        return logger

    # File handler
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.INFO)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


logger = setup_logger()

# =========================
# Binance Client
# =========================

def create_client():
    """
    Create Binance Futures client (Testnet enabled)
    """
    if not API_KEY or not API_SECRET:
        raise EnvironmentError("❌ BINANCE_API_KEY or BINANCE_API_SECRET not set")

    client = Client(API_KEY, API_SECRET, testnet=True)
    return client

# =========================
# Validations
# =========================

def validate_symbol(symbol, client=None):
    """
    Validate futures trading symbol
    """
    if not isinstance(symbol, str) or len(symbol) < 5:
        raise ValueError(f"Invalid symbol format: {symbol}")

    if client:
        info = client.futures_exchange_info()
        symbols = [s["symbol"] for s in info["symbols"]]
        if symbol not in symbols:
            raise ValueError(f"Symbol {symbol} not found on Binance Futures")


def validate_quantity(quantity):
    """
    Validate order quantity
    """
    if not isinstance(quantity, (int, float)) or quantity <= 0:
        raise ValueError(f"Invalid quantity: {quantity}")


def validate_price(price):
    """
    Validate order price
    """
    if not isinstance(price, (int, float)) or price <= 0:
        raise ValueError(f"Invalid price: {price}")

# =========================
# Helpers
# =========================

def get_min_qty(symbol):
    """
    Calculate minimum tradable quantity based on MIN_NOTIONAL
    """
    client = create_client()
    info = client.futures_exchange_info()

    for s in info["symbols"]:
        if s["symbol"] == symbol:
            min_notional = float(
                [f["notional"] for f in s["filters"] if f["filterType"] == "MIN_NOTIONAL"][0]
            )
            price = float(client.futures_symbol_ticker(symbol=symbol)["price"])
            min_qty = min_notional / price
            return round(min_qty, 6)

    raise ValueError(f"Symbol {symbol} not found in Futures exchange info")


def adjust_precision(quantity, step_size):
    """
    Adjust quantity according to step size
    """
    precision = int(round(-math.log(float(step_size), 10), 0))
    return round(quantity, precision)

