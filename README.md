# Trading Bot — Binance Futures Testnet

A Python CLI trading bot for placing Market and Limit orders on Binance Futures Testnet (USDT-M).

## Setup

1. Clone the repository
2. Create and activate virtual environment:
```bash
   python -m venv venv
   venv\Scripts\activate
```
3. Install dependencies:
```bash
   python -m pip install python-binance requests typer
```
4. Add your Binance Futures Testnet API credentials in `cli.py`:
```python
   API_KEY = "your_api_key_here"
   API_SECRET = "your_api_secret_here"
```

## How to Run

### Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 95000
```

## Project Structure

## Assumptions

- Binance Futures Testnet (USDT-M) is used — not real funds
- Time offset is auto-calculated to handle clock skew
- Minimum quantity for BTCUSDT is 0.001
- Log file is saved at `logs/trading_bot.log`