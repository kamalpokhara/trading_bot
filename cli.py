"""
CLI entry point for the trading bot.

Usage:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
"""

import argparse
import sys

from bot.logging_config import get_logger
from bot.orders import place_order
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_stop_price,
    validate_symbol,
)

logger = get_logger()


def parse_args():
    parser = argparse.ArgumentParser(description="Place orders on Binance Futures Demo Trading.")
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, default=None, help="Required for LIMIT and STOP_LIMIT orders")
    parser.add_argument("--stop-price", type=float, default=None, dest="stop_price", help="Required for STOP_LIMIT orders")
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)
    except ValueError as e:
        print(f"Input error: {e}")
        sys.exit(1)

    print("\nOrder Request")
    print(f"  Symbol:     {symbol}")
    print(f"  Side:       {side}")
    print(f"  Type:       {order_type}")
    print(f"  Quantity:   {quantity}")
    if price is not None:
        print(f"  Price:      {price}")
    if stop_price is not None:
        print(f"  Stop Price: {stop_price}")

    result = place_order(symbol, side, order_type, quantity, price, stop_price)

    print("\nOrder Response")
    if result["success"]:
        data = result["data"]
        print(f"  Order ID:     {data.get('orderId')}")
        print(f"  Status:       {data.get('status')}")
        print(f"  Executed Qty: {data.get('executedQty')}")
        print(f"  Avg Price:    {data.get('avgPrice', 'N/A')}")
        print("\n✅ Order placed successfully.\n")
    else:
        print(f"  Error: {result['error']}")
        print("\n❌ Order failed.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()