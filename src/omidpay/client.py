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
    """
    Synchronous client for OmidPay API.
    Provides access to authentication, bill, and transaction resources.
    """

    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = SyncHTTPClient(base_url=config.base_url, timeout=config.timeout, verify_ssl=config.verify_ssl)
        self._auth = Auth(self.http, self.config)
        self._transactions = Transaction(self.http, self.config)
        self._bill = Bill(self.http, self.config)

    def __enter__(self):
        if not self.config.session_id:
            self._auth.login()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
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
    "Asynchronous client for OmidPay API. async context management to handle authentication and HTTP lifecycle"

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
        if not self.config.session_id:
            await self._auth.login()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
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
