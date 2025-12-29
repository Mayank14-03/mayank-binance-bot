from src.utils import create_client

try:
    client = create_client()
    acc = client.futures_account()
    print("✅ Futures connection successful")
    print("Can Trade:", acc["canTrade"])
except Exception as e:
    print("❌ Connection failed:", e)
