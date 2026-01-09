import requests

class TradingSDK:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_instruments(self):
        return requests.get(f"{self.base_url}/api/v1/instruments").json()

    def place_order(self, payload):
        return requests.post(f"{self.base_url}/api/v1/orders", json=payload).json()
