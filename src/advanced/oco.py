import sys
from src.utils import (
    create_client,
    validate_symbol,
    validate_quantity,
    validate_price,
    logger,
)

def ensure_hedge_mode(client):
    try:
        mode = client.futures_get_position_mode()
        if not mode["dualSidePosition"]:
            client.futures_change_position_mode(dualSidePosition=True)
            logger.info("✅ Hedge mode enabled")
        else:
            logger.info("ℹ️ Hedge mode already enabled")
    except Exception as e:
        logger.error(f"⚠️ Hedge mode check failed: {e}")

def cancel_existing_tp_sl(client, symbol, position_side):
    open_orders = client.futures_get_open_orders(symbol=symbol)
    for order in open_orders:
        if (
            order["positionSide"] == position_side
            and order["type"] in ["TAKE_PROFIT_MARKET", "STOP_MARKET"]
        ):
            client.futures_cancel_order(
                symbol=symbol,
                orderId=order["orderId"]
            )
            logger.info(f"🗑️ Cancelled old TP/SL order {order['orderId']}")

def futures_oco(symbol, side, quantity, take_profit, stop_loss):
    client = create_client()

    ensure_hedge_mode(client)

    validate_symbol(symbol, client)
    validate_quantity(quantity)
    validate_price(take_profit)
    validate_price(stop_loss)

    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    position_side = "LONG" if side == "BUY" else "SHORT"
    exit_side = "SELL" if side == "BUY" else "BUY"

    cancel_existing_tp_sl(client, symbol, position_side)

    mark_price = float(client.futures_mark_price(symbol=symbol)["markPrice"])
    logger.info(f"Current mark price: {mark_price}")
    logger.info("📌 Placing Futures OCO (TP + SL)")

    try:
        # TAKE PROFIT
        client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            positionSide=position_side,
            type="TAKE_PROFIT_MARKET",
            stopPrice=take_profit,
            quantity=quantity,
            workingType="MARK_PRICE"
        )
        logger.info("✅ Take Profit order placed")

        # STOP LOSS
        client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            positionSide=position_side,
            type="STOP_MARKET",
            stopPrice=stop_loss,
            quantity=quantity,
            workingType="MARK_PRICE"
        )
        logger.info("✅ Stop Loss order placed")

    except Exception as e:
        logger.error(f"❌ OCO failed: {e}")
        raise

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage: python -m src.advanced.oco SYMBOL BUY/SELL QTY TP SL")
        sys.exit(1)

    futures_oco(
        sys.argv[1],
        sys.argv[2],
        float(sys.argv[3]),
        float(sys.argv[4]),
        float(sys.argv[5]),
    )
