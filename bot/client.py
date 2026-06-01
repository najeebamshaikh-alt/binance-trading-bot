from binance.client import Client
from dotenv import load_dotenv
import os


class BinanceFuturesClient:
    def __init__(self):
        load_dotenv()

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=True
        )

    def get_client(self):
        return self.client