import sys
from src.utils import create_client, validate_symbol, validate_quantity, logger

def market_order(symbol, side, quantity):
    """
    Place a Binance Futures MARKET order (LONG/SHORT) with logging.
    """
    client = create_client()
    validate_symbol(symbol, client)
    validate_quantity(quantity)

    side = side.upper()
    position_side = "LONG" if side == "BUY" else "SHORT"

    logger.info(f"Placing FUTURES MARKET order | {symbol} | {side} | {quantity} | {position_side}")

    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
            positionSide=position_side
        )
        logger.info(f"✅ Market order placed successfully: {order}")
    except Exception as e:
        logger.error(f"❌ Market order failed: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python -m src.market_orders SYMBOL BUY/SELL QTY")
        sys.exit(1)

    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])

    market_order(symbol, side, quantity)
