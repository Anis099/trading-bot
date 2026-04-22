import time
import requests
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logger

logger = setup_logger("client")

def get_server_time_offset() -> int:
    try:
        response = requests.get("https://testnet.binancefuture.com/fapi/v1/time")
        server_time = response.json()["serverTime"]
        local_time = int(time.time() * 1000)
        offset = server_time - local_time
        logger.info(f"Time offset calculated: {offset}ms")
        return offset
    except Exception as e:
        logger.warning(f"Could not fetch server time: {e}. Using offset 0.")
        return 0

def get_client(api_key: str, api_secret: str) -> Client:
    try:
        offset = get_server_time_offset()
        client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=True
        )
        client.timestamp_offset = offset
        logger.info("Binance Futures Testnet client initialized successfully.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize client: {e}")
        raise