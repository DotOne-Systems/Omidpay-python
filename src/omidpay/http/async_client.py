from typing import Any

import httpx

from .base import BaseHTTPClient


class AsyncHTTPClient(BaseHTTPClient):
    "Asynchronous HTTP client"

    def __init__(self, base_url, timeout) -> None:
        super().__init__(base_url, timeout)
        self.client = httpx.AsyncClient(
            timeout=timeout,
            headers={"Content-Type": "application/json"},
        )

    async def post(self, path: str, *, json: dict[str, Any]) -> dict[str, Any]:
        url = f"{self.base_url}{path}"

        try:
            response = await self.client.post(url=url, json=json)
            response.raise_for_status()
            return response.json()

        except httpx._exceptions.ConnectTimeout as e:
            raise e

    async def close(self) -> None:
        await self.client.aclose()
