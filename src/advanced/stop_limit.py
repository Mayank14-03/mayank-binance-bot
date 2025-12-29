# src/advanced/stop_limit.py

import sys
import logging
from src.utils import create_client, validate_symbol, validate_quantity, validate_price

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)


def place_stop_limit(symbol, side, quantity, stop_price, limit_price):
    client = create_client()

    logging.info(
        f"Placing STOP-LIMIT order | {symbol} | {side} | {quantity} | stop={stop_price} limit={limit_price}"
    )

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="STOP",
        quantity=quantity,
        stopPrice=stop_price,
        price=limit_price,
        timeInForce="GTC",
        positionSide="LONG" if side == "BUY" else "SHORT"
    )

    logging.info(f"STOP-LIMIT order placed successfully: {order}")
    print("✅ Stop-Limit order placed successfully")


if __name__ == "__main__":
    if len(sys.argv) != 6:
        print(
            "Usage: python -m src.advanced.stop_limit SYMBOL BUY/SELL QTY STOP_PRICE LIMIT_PRICE"
        )
        sys.exit(1)

    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    stop_price = float(sys.argv[4])
    limit_price = float(sys.argv[5])

    # Validation
    validate_symbol(symbol)
    validate_quantity(quantity)
    validate_price(stop_price)
    validate_price(limit_price)

    place_stop_limit(symbol, side, quantity, stop_price, limit_price)
