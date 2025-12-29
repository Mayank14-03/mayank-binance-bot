import sys
import logging
from src.utils import create_client, validate_symbol, validate_quantity, validate_price

# Logging setup
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    client = create_client()

    validate_symbol(symbol)
    validate_quantity(quantity)
    validate_price(price)

    position_side = "LONG" if side.upper() == "BUY" else "SHORT"

    try:
        logging.info(f"Placing LIMIT order | {symbol} | {side} | {quantity} @ {price}")
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC",
            positionSide=position_side
        )
        logging.info(f"LIMIT order placed successfully: {order}")
        print("✅ Limit order placed successfully")
    except Exception as e:
        logging.error(f"LIMIT order failed: {e}")
        print(f"❌ Error placing limit order: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python -m src.limit_orders BTCUSDT BUY 0.01 90000")
        sys.exit(1)

    _, symbol, side, quantity, price = sys.argv
    place_limit_order(symbol, side, float(quantity), float(price))
