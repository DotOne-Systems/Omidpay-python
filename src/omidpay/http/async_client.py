from omidpay.http.base import BaseHTTPClient
import httpx


class AsyncHTTPClient(BaseHTTPClient):
    async def post(self, path: str, json: dict) -> dict:
        async with httpx.AsyncClient(...) as client:
            r = await client.post(...)
            return r.json()

