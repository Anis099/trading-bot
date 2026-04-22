import typer
from bot.client import get_client
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

app = typer.Typer()
logger = setup_logger("cli")

API_KEY = "oyIDqVCmRjx2cGUdRkLpKpsQpmrdVl1RLMdCUAwrVaUfm6965qkTvEv2GdejGm8m"
API_SECRET = "KHOxM6oGqgRa98yVh0W4hmF56hwVjHdf1rFS6JVzVGaV4REOiv6iBIVZtrsKnEqB"

@app.command("trade")
def trade(
    symbol: str = typer.Option(..., help="Trading pair e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT orders)"),
):
    try:
        validate_inputs(symbol, side, order_type, quantity, price)

        print(f"\n--- Order Request ---")
        print(f"Symbol    : {symbol.upper()}")
        print(f"Side      : {side.upper()}")
        print(f"Type      : {order_type.upper()}")
        print(f"Quantity  : {quantity}")
        if price:
            print(f"Price     : {price}")
        print("--------------------\n")

        client = get_client(API_KEY, API_SECRET)

        if order_type.upper() == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        else:
            response = place_limit_order(client, symbol, side, quantity, price)

        print(f"✅ Order placed successfully!")
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        print(f"❌ Validation Error: {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        logger.error(f"Order failed: {e}")
        print(f"❌ Order Failed: {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    typer.run(trade)