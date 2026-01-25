from src.omidpay.resources import Auth, AsyncAuth, Transaction, AsyncTransaction, Bill, AsyncBill
from src.omidpay import OmidPayConfig
from src.omidpay.http import SyncHTTPClient
from src.omidpay.http import AsyncHTTPClient


class OmidPayClient:
    """
    Synchronous client for OmidPay API.

    Provides access to authentication and transaction resources.

    :param config: OmidPay configuration object
    :type config: OmidPayConfig
    """
    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = SyncHTTPClient(...)
        self._auth = Auth(self.http, self.config)
        self._transactions = Transaction(self.http, self.config)
        self._bill = Bill(self.http, self.config)

    def __enter__(self):
        """Enter context manager (synchronous)."""
        self._auth.login()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context manager and close HTTP connection."""
        self.http.close()


    @property
    def transactions(self) -> Transaction:
        """Access the Transaction resource."""
        return self._transactions

    @property
    def auth(self) -> Auth:
        """Access the Auth resource."""
        return self._auth

    @property
    def bill(self) -> Bill:
        """Access the Bill resource."""
        return self._bill

class AsyncOmidPayClient:
    """
    Asynchronous client for OmidPay API.

    Supports async context management to handle authentication and HTTP lifecycle.

    :param config: OmidPay configuration object
    :type config: OmidPayConfig
    """
    def __init__(self, config: OmidPayConfig):
        self.config = config
        self.http = AsyncHTTPClient()
        self._auth = AsyncAuth(self.http, self.config)
        self._transactions = AsyncTransaction(self.http, self.config)
        self._bill = AsyncBill(self.http, self.config)

    async def __aenter__(self):
        """Enter async context manager, performing login."""
        await self._auth.login()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Exit async context manager and close HTTP connection."""
        await self.http.close()

    @property
    def transactions(self) -> AsyncTransaction:
        """Access the AsyncTransaction resource."""
        return self._transactions

    @property
    def auth(self) -> AsyncAuth:
        """Access the Auth resource."""
        return self._auth

    @property
    def bill(self) -> AsyncBill:
        """Access the Bill resource."""
        return self._bill
