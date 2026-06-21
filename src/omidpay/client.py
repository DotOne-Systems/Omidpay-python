"""Client entry points for synchronous and asynchronous OmidPay usage."""

from omidpay.resources import (
    Auth,
    AsyncAuth,
    Bill,
    AsyncBill,
    Transaction,
    AsyncTransaction,
)
from omidpay import OmidPayConfig
from omidpay.http import SyncHTTPClient
from omidpay.http import AsyncHTTPClient


class OmidPayClient:
    "Synchronous client for OmidPay"

    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = SyncHTTPClient(base_url=config.base_url, timeout=config.timeout, verify_ssl=config.verify_ssl)
        self._auth = Auth(self.http, self.config)
        self._transactions = Transaction(self.http, self.config)
        self._bill = Bill(self.http, self.config)

    def __enter__(self):
        "Enter a context manager that auto-closes the HTTP session"
        return self

    def __exit__(self, exc_type, exc, tb):
        "Close the HTTP session when exiting a context manager"
        self.http.close()

    @property
    def transactions(self) -> Transaction:
        return self._transactions

    @property
    def auth(self) -> Auth:
        return self._auth

    @property
    def bill(self) -> Bill:
        return self._bill


class AsyncOmidPayClient:
    "OmidPay async client"
    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = AsyncHTTPClient(
            base_url=config.base_url,
            timeout=config.timeout if hasattr(config, "timeout") else 30,
            verify_ssl=config.verify_ssl if hasattr(config, "verify_ssl") else True,
        )
        self._auth = AsyncAuth(self.http, self.config)
        self._transactions = AsyncTransaction(self.http, self.config)
        self._bill = AsyncBill(self.http, self.config)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.http.close()

    @property
    def transactions(self) -> AsyncTransaction:
        return self._transactions

    @property
    def auth(self) -> AsyncAuth:
        return self._auth

    @property
    def bill(self) -> AsyncBill:
        return self._bill
