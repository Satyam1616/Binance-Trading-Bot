import os
import json
from dotenv import load_dotenv
from binance.client import Client


def main():
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    client = Client(api_key, api_secret, testnet=True)
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    try:
        data = client.futures_account()
        print(json.dumps(data))
    except Exception as e:
        print(str(e))


if __name__ == "__main__":
    main()

