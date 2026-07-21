"""
Quick sanity check: confirms the client can reach Binance Demo Trading
and that API keys are valid. Run this once before building order logic.
"""

from bot.client import get_client

if __name__ == "__main__":
    client = get_client()
    server_time = client.futures_time()
    print("Connected successfully. Server time:", server_time)