"""
twap.py
Execute TWAP orders on Binance Futures.

Usage:
python -m src.advanced.twap SYMBOL SIDE TOTAL_QUANTITY NUM_ORDERS INTERVAL_SECONDS
Example:
python -m src.advanced.twap BTCUSDT BUY 0.01 5 60
This will buy 0.01 BTC in 5 equal parts every 60 seconds.
"""

import sys
import time
from src.utils import create_client
import logging

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

def twap_order(symbol, side, total_qty, num_orders, interval_sec):
    client = create_client()
    
    # Step 1: Cancel existing TP/SL orders for safety
    open_orders = client.futures_get_open_orders(symbol=symbol)
    for order in open_orders:
        if order["positionSide"] in ["LONG", "SHORT"] and order["type"] in ["STOP_MARKET", "TAKE_PROFIT_MARKET"]:
            client.futures_cancel_order(symbol=symbol, orderId=order["orderId"])
            logger.info(f"Cancelled orderId: {order['orderId']}")

    # Step 2: Check positions
    positions = client.futures_position_information(symbol=symbol)
    for pos in positions:
        amt = float(pos["positionAmt"])
        if amt > 0:
            client.futures_create_order(
                symbol=symbol,
                side="SELL",
                type="MARKET",
                quantity=amt,
                positionSide="LONG"
            )
            logger.info(f"Closed LONG {amt} {symbol}")
        elif amt < 0:
            client.futures_create_order(
                symbol=symbol,
                side="BUY",
                type="MARKET",
                quantity=abs(amt),
                positionSide="SHORT"
            )
            logger.info(f"Closed SHORT {abs(amt)} {symbol}")

    # Step 3: Execute TWAP
    qty_per_order = round(total_qty / num_orders, 8)  # Adjust precision as needed
    logger.info(f"Starting TWAP: {num_orders} orders of {qty_per_order} {symbol} every {interval_sec}s")
    
    for i in range(num_orders):
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type="MARKET",
            quantity=qty_per_order,
            positionSide="LONG" if side.upper() == "BUY" else "SHORT"
        )
        logger.info(f"Placed order {i+1}/{num_orders}: {order}")
        if i < num_orders - 1:
            time.sleep(interval_sec)

    logger.info("TWAP execution completed.")

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage: python -m src.advanced.twap SYMBOL SIDE TOTAL_QUANTITY NUM_ORDERS INTERVAL_SECONDS")
        sys.exit(1)

    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    total_qty = float(sys.argv[3])
    num_orders = int(sys.argv[4])
    interval_sec = int(sys.argv[5])

    twap_order(symbol, side, total_qty, num_orders, interval_sec)
