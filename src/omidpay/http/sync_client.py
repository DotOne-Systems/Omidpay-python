import requests
from omidpay.http.base import BaseHTTPClient


class SyncHTTPClient(BaseHTTPClient):
    def post(self, path: str, json: dict) -> dict:
        return requests.post(...).json()

