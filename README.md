# Binance Futures Testnet Trading Bot

A simplified CLI trading bot for placing Market and Limit orders on Binance Futures Testnet (USDT-M), built with a clean separation between the API client layer and the CLI layer.

## Features

- Place MARKET and LIMIT orders (BUY/SELL)
- CLI input validation before any API call
- Structured logging of requests, responses, and errors to a log file
- Clear success/failure output with order details

## Project Structure

trading_bot/
├── bot/
│   ├── client.py          # Binance client wrapper (testnet)
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
├── logs/                  # Log files output directory
├── cli.py                 # CLI entry point
├── requirements.txt
└── README.md

## Setup

1. **Clone the repo**

```bash
   git clone https://github.com/kamalpokhara/trading_bot
   cd trading_bot
```

2. **Create and activate a virtual environment**

```bash
   python3 -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
   pip install -r requirements.txt
```

4. **Set up Binance Futures Testnet API credentials**
   - Register at [testnet.binancefuture.com](https://testnet.binancefuture.com)
   - Generate an API key and secret
   - Create a `.env` file in the project root:

```
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

## Usage

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

### Arguments

| Argument     | Required           | Description                  |
| ------------ | ------------------ | ---------------------------- |
| `--symbol`   | Yes                | Trading pair, e.g. `BTCUSDT` |
| `--side`     | Yes                | `BUY` or `SELL`              |
| `--type`     | Yes                | `MARKET` or `LIMIT`          |
| `--quantity` | Yes                | Order quantity               |
| `--price`    | Required for LIMIT | Limit price                  |

## Logs

All API requests, responses, and errors are logged to `logs/trading_bot.log`. Sample logs from a MARKET and a LIMIT order are included in the `logs/` folder.

## Assumptions

> ⚠️ **Note:** The task description references `testnet.binancefuture.com`, which Binance has since retired in favor of Demo Trading (API-only). This project uses the current base URL `https://demo-fapi.binance.com` accordingly.

- (to be filled in — e.g. quantity/price precision, testnet-only usage, etc.)

## Notes

- This bot is built and tested against Binance Futures Testnet only. Do not use with live/mainnet credentials.
