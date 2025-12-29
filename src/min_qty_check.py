from binance.client import Client
import os

# Load API keys from .env
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

client = Client(API_KEY, API_SECRET)

# Get Futures exchange info
info = client.futures_exchange_info()

# Find BTCUSDT filters
for s in info['symbols']:
    if s['symbol'] == 'BTCUSDT':
        print(s['filters'])
