from bot.logging_config import setup_logger

logger = setup_logger("validators")

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    if not symbol:
        raise ValueError("Symbol cannot be empty.")

    if side.upper() not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")

    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT.")

    if quantity <= 0:
        raise ValueError(f"Quantity must be greater than 0. Got: {quantity}")

    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price is required and must be greater than 0 for LIMIT orders.")

    logger.info(f"Inputs validated — Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")