from typing import Any

import requests

from src.omidpay.http import BaseHTTPClient


class SyncHTTPClient(BaseHTTPClient):
    "Synchronous HTTP client"

    def __init__(self, base_url, timeout):
        super().__init__(base_url, timeout)
        self.session = requests.Session()

    def post(self, path: str, data: dict[str, Any]) -> dict[str, Any]:
        try:
            url = f"{self.base_url}{path}"
            response = self.session.post(url, data=data, headers={"Content-Type": "application/json"},)
            response.raise_for_status()
        except requests.exceptions.ConnectTimeout as e:
            raise e
        except requests.exceptions.ConnectionError as e:
            raise e

        return response.json()
    
    def close(self)-> None:
        return self.session.close()

