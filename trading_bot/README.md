# Trading Bot (Binance Futures Testnet)

A small Python app to place MARKET and LIMIT orders on Binance USDT-M Futures Testnet.

## Features

- MARKET and LIMIT orders
- BUY and SELL sides
- CLI with validation
- Structured client/API and command layers
- Logging to file
- Exception handling for input, API, and network

## Prerequisites

- Python 3.9+
- Binance Futures Testnet account with API key and secret

## Setup

1. Create and enable a Binance Futures Testnet account.
2. Generate API credentials.
3. Clone or download this project.
4. Install dependencies:

```bash
pip install -r trading_bot/requirements.txt
```

5. Set environment variables:
   - `BINANCE_API_KEY`
   - `BINANCE_API_SECRET`
   - Optional: `BINANCE_BASE_URL` (defaults to `https://testnet.binancefuture.com`)

You can create a `.env` file at the project root:

```
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret
```

## Run

Examples:

```bash
python trading_bot/cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

```bash
python trading_bot/cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 80000
```

Output shows request summary and response details, including `orderId`, `status`, `executedQty`, and `avgPrice` when available.

## Logging

- Logs are written to `trading_bot/logs/trading_bot.log`.
- Includes API requests, responses, and errors.

## Structure

```
trading_bot/
  bot/
    __init__.py
    client.py
    orders.py
    validators.py
    logging_config.py
  cli.py
  README.md
  requirements.txt
```

## Assumptions

- Quantity and price precision are provided correctly for the chosen symbol.
- For LIMIT orders, `timeInForce` is `GTC`.
- `avgPrice` is retrieved via order query and may not be immediately available.
