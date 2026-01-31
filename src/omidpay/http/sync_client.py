from typing import Any

import requests

from .base import BaseHTTPClient


class SyncHTTPClient(BaseHTTPClient):
    "Synchronous HTTP client"

    def __init__(self, base_url, timeout, verify_ssl=True):
        super().__init__(base_url, timeout, verify_ssl)
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def post(self, path: str, *, json: dict[str, Any]) -> dict[str, Any]:
        try:
            url = f"{self.base_url}{path}"
            response = self.session.post(url, json=json, timeout=self.timeout, verify=self.verify_ssl)
            response.raise_for_status()
        except requests.exceptions.ConnectTimeout as e:
            raise e
        except requests.exceptions.ConnectionError as e:
            raise e

        return response.json()

    def close(self) -> None:
        return self.session.close()
