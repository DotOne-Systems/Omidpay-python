from src.omidpay.resources.transactions import TransactionResource
from src.omidpay.resources import Auth, AsyncAuth
from src.omidpay import OmidPayConfig
from src.omidpay.http import SyncHTTPClient
from src.omidpay.http import AsyncHTTPClient


class OmidPayClient:
    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = SyncHTTPClient(...)
        self.auth = Auth(self.http, self.config)
        self.transactions = TransactionResource(self.http, self.config)
        self.auth.login()

    @property
    def transactions(self) -> TransactionResource:
        ...

    @property
    def auth(self) -> Auth:
        ...


class AsyncOmidPayClient:
    def __init__(self, config):
        self.config = config
        self.http = AsyncHTTPClient(...)
        self.auth = AsyncAuth(self.http, self.config)
        self.transactions = TransactionResource(self.http, self.config)

    async def create_transaction(self, **kwargs):
        await self._ensure_authenticated()
        return await self.transactions.create(**kwargs)
