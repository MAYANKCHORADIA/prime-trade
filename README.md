# PrimeTrade — Binance Futures Testnet Trading Bot

A lightweight command-line trading bot that places **USDT-M futures orders** on the [Binance Futures Testnet](https://testnet.binancefuture.com). Built with Python, `python-binance`, and a clean modular architecture.

---

## Features

- **CLI-driven** — place orders directly from the terminal with `argparse`.
- **Input validation** — catches invalid sides, order types, quantities, and missing prices before hitting the API.
- **Dual logging** — every action is logged to both the console and `bot.log`.
- **Testnet-safe** — connects exclusively to the Binance Futures Testnet; no real funds are at risk.

---

## Project Structure

```
primetrade/
├── cli.py                  # CLI entry point
├── requirements.txt        # Python dependencies
├── .env                    # API credentials (you create this)
└── bot/
    ├── __init__.py
    ├── client.py           # Binance client initialisation
    ├── logging_config.py   # Logging setup (console + file)
    ├── orders.py           # Order placement logic
    └── validators.py       # Input validation
```

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd primetrade
```

### 2. Create and activate a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a file named `.env` in the project root with your **Binance Futures Testnet** API credentials:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

> You can generate testnet keys at <https://testnet.binancefuture.com>.

---

## Usage

### Place a MARKET order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a LIMIT order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 2000.00
```

### View all available options

```bash
python cli.py --help
```

### Example output

```
2026-06-05 17:35:00 | INFO     | Inputs validated successfully.
2026-06-05 17:35:01 | INFO     | Binance Futures Testnet client initialised successfully.
2026-06-05 17:35:01 | INFO     | Placing order — symbol=BTCUSDT  side=BUY  type=MARKET  qty=0.01  price=None
2026-06-05 17:35:02 | INFO     | Order placed successfully — orderId=123456  status=FILLED  executedQty=0.01  avgPrice=68500.00
2026-06-05 17:35:02 | INFO     | Done.
```

All logs are also written to **`bot.log`** in the project root.

---

## Assumptions

| Assumption | Detail |
|---|---|
| **Testnet only** | The bot connects exclusively to `https://testnet.binancefuture.com`. It does **not** interact with the live Binance exchange. |
| **USDT-M Futures** | All orders are placed on the USDT-margined futures market via `client.futures_create_order()`. |
| **Time-in-Force** | LIMIT orders default to **GTC** (Good-Til-Cancelled). |
| **Supported order types** | Only `MARKET` and `LIMIT` orders are supported. |
| **Supported sides** | Only `BUY` and `SELL` are accepted (case-insensitive). |
| **No position management** | The bot places individual orders; it does not track open positions, balances, or implement stop-loss / take-profit logic. |

---

## License

This project is for **educational and testing purposes only**. Use at your own risk.
