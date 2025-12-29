# Binance USDT-M Futures Trading Bot (CLI)

A Python-based **CLI trading bot for Binance USDT-M Futures** supporting
basic and advanced order types with robust validation, structured logging,
and a modular codebase.

---

## 📁 Project Structure

mayank-binance-bot/
│
├── src/
│ ├── utils.py
│ ├── market_orders.py
│ ├── limit_orders.py
│ └── advanced/
│ ├── oco.py
│ ├── stop_limit.py
│ └── twap.py
│
├── bot.log
├── README.md
├── report.pdf
└── .env


---

## ⚙️ Setup Instructions

### 1️⃣ Python Version
- Python **3.9+** recommended

---

### 2️⃣ Create Virtual Environment (Optional)
```bash
python -m venv venv
venv\Scripts\activate


3️⃣ Install Dependencies
bash
Copy code
pip install python-binance python-dotenv


4️⃣ Binance API Setup
Log in to Binance

Go to API Management

Create System Generated API

Enable:

✅ Futures Trading

Copy API KEY and SECRET

Create a .env file in the project root:

env
Copy code
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_secret_here
⚠️ Never commit .env to GitHub

▶️ How to Run the Bot
All commands must be executed from the project root directory.


🟢 Market Order:
bash
Copy code
python -m src.market_orders BTCUSDT BUY 0.01


🟡 Limit Order:
bash
Copy code
python -m src.limit_orders BTCUSDT BUY 0.01 90000


🔵 Stop-Limit Order:
bash
Copy code
python -m src.advanced.stop_limit BTCUSDT BUY 0.01 90500 90000
90500 → Stop Price

90000 → Limit Price


🟣 OCO Order (Take Profit + Stop Loss):
bash
Copy code
python -m src.advanced.oco BTCUSDT BUY 0.01 95000 88000


🟠 TWAP Order:
bash
Copy code
python -m src.advanced.twap BTCUSDT BUY 0.05 5 10
Arguments:

0.05 → Total quantity

5 → Number of chunks

10 → Interval in seconds


🧾 Logging:
All bot activity is logged in bot.log with timestamps.

Includes:

Order placement

API responses

Errors & exceptions

Example:

pgsql
Copy code
2025-01-13 14:22:01 | INFO | Placing LIMIT order BTCUSDT BUY 0.01 @ 90000


✅ Validation & Safety
The bot validates:

Trading symbol

Quantity & prices

Order direction

Position side (Hedge Mode supported)

Additional features:

Automatic hedge mode handling

Existing TP/SL cancellation before new OCO


⚠️ Notes:
Works on Binance Futures Testnet or Live, depending on API keys

Ensure sufficient USDT balance

Orders may remain NEW until filled

API rate limits apply



📌 Submission:
Repository Name: mayank-binance-bot

Includes:

Source code

bot.log

README.md

report.pdf

Shared as a private GitHub repository


👤 Author:-Mayank Korde
Binance Futures Trading Bot – Assignment Submission



