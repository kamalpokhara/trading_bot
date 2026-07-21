"""
Input validation for order parameters.

Each function raises ValueError with a clear message on invalid input,
so the CLI layer can catch and display errors before any API call is made.
"""

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}


def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValueError(f"Invalid symbol: '{symbol}'. Expected format like 'BTCUSDT'.")
    return symbol.upper()


def validate_side(side: str) -> str:
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side: '{side}'. Must be one of {VALID_SIDES}.")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type: '{order_type}'. Must be one of {VALID_ORDER_TYPES}.")
    return order_type


def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError(f"Invalid quantity: {quantity}. Must be greater than 0.")
    return quantity


def validate_price(price: float | None, order_type: str) -> float | None:
    if order_type in ("LIMIT", "STOP_LIMIT"):
        if price is None or price <= 0:
            raise ValueError(f"A positive price is required for {order_type} orders.")
    return price


def validate_stop_price(stop_price: float | None, order_type: str) -> float | None:
    if order_type == "STOP_LIMIT":
        if stop_price is None or stop_price <= 0:
            raise ValueError("A positive stop price is required for STOP_LIMIT orders.")
    return stop_price