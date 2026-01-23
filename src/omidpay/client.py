from omidpay.resources.transactions import TransactionResource
from omidpay.resources.auth import AuthResource
from omidpay.config import OmidPayConfig
from omidpay.http.sync_client import SyncHTTPClient
from omidpay.http.async_client import AsyncHTTPClient


class OmidPayClient:
    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = SyncHTTPClient(...)
        self.auth = AuthResource(self.http, self.config)
        self.transactions = TransactionResource(self.http, self.config)
        self.auth.login()

    @property
    def transactions(self) -> TransactionResource:
        ...

    @property
    def auth(self) -> AuthResource:
        ...


class AsyncOmidPayClient:
    def __init__(self, config):
        self.config = config
        self.http = AsyncHTTPClient(...)
        self.auth = AuthResource(self.http, self.config)
        self.transactions = TransactionResource(self.http, self.config)

    async def create_transaction(self, **kwargs):
        await self._ensure_authenticated()
        return await self.transactions.create(**kwargs)
