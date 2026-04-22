from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logger

logger = setup_logger("orders")

def place_market_order(client: Client, symbol: str, side: str, quantity: float):
    try:
        logger.info(f"Placing MARKET order — Symbol: {symbol}, Side: {side}, Qty: {quantity}")
        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"MARKET order response: {response}")
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API error (MARKET): {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error (MARKET): {e}")
        raise


def place_limit_order(client: Client, symbol: str, side: str, quantity: float, price: float):
    try:
        logger.info(f"Placing LIMIT order — Symbol: {symbol}, Side: {side}, Qty: {quantity}, Price: {price}")
        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logger.info(f"LIMIT order response: {response}")
        return response
    except BinanceAPIException as e:
        logger.error(f"Binance API error (LIMIT): {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error (LIMIT): {e}")
        raise