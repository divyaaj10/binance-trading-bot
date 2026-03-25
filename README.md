# Binance Futures Trading Bot (Testnet)

## 📌 Objective
A Python CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.

## 🚀 Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input using argparse
- Input validation
- Logging of requests, responses, and errors
- Structured modular code

## ⚙️ Setup

1. Clone the repository:
git clone <your-repo-link>

2. Navigate to project:
cd trading_bot

3. Install dependencies:
pip install -r requirements.txt

## ▶️ How to Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## 📄 Output
- Displays order request summary
- Displays order response (orderId, status, executedQty, avgPrice)
- Shows success/failure message

## 📝 Logging
Logs are stored in:
bot.log

Includes:
- API requests
- Responses
- Errors

## ⚠️ Assumptions
Due to Binance Testnet API access limitations, order responses may be simulated while maintaining full structure and logging.

## 📦 Requirements
- Python 3.x
- python-binance
- python-dotenv