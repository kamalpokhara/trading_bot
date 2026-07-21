"""
Order placement logic for Binance Futures Demo Trading.

Takes validated input, places the order via the Binance client,
and logs the request/response/error. Returns a plain dict result
so the CLI layer can format output without touching Binance internals.
"""

from binance.exceptions import BinanceAPIException, BinanceRequestException
from requests.exceptions import RequestException

from bot.client import get_client
from bot.logging_config import get_logger

logger = get_logger()


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
    stop_price: float | None = None,
) -> dict:
    """Place a MARKET, LIMIT, or STOP_LIMIT order and return a result dict.

    Result dict shape:
        {"success": bool, "data": dict | None, "error": str | None}
    """
    client = get_client()

    # Binance Futures uses "STOP" as the API type for a stop-limit order
    api_order_type = "STOP" if order_type == "STOP_LIMIT" else order_type

    order_params = {
        "symbol": symbol,
        "side": side,
        "type": api_order_type,
        "quantity": quantity,
    }
    if order_type == "LIMIT":
        order_params["price"] = price
        order_params["timeInForce"] = "GTC"
    elif order_type == "STOP_LIMIT":
        order_params["price"] = price
        order_params["stopPrice"] = stop_price
        order_params["timeInForce"] = "GTC"

    logger.info("Placing order | request: %s", order_params)

    try:
        response = client.futures_create_order(**order_params)
        logger.info("Order placed successfully | response: %s", response)
        return {"success": True, "data": response, "error": None}

    except (BinanceAPIException, BinanceRequestException) as e:
        logger.error("Binance API error: %s", e)
        return {"success": False, "data": None, "error": str(e)}

    except RequestException as e:
        logger.error("Network error while placing order: %s", e)
        return {"success": False, "data": None, "error": f"Network error: {e}"}