from src.omidpay.resources import Transaction, AuthResource, AsyncTransaction
from src.omidpay.http import SyncHTTPClient, AsyncHTTPClient
from src.omidpay import OmidPayConfig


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
        self.auth = AuthResource(self.http, self.config)
        self._transactions = Transaction(self.http, self.config)
        self.auth.login()

    def __enter__(self):
        """Enter context manager (synchronous)."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context manager and close HTTP connection."""
        self.http.close()

    @property
    def transactions(self) -> Transaction:
        """Access the Transaction resource."""
        return self._transactions

    @property
    def auth(self) -> AuthResource:
        """Access the Auth resource."""
        return self.auth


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
        self._auth = AuthResource(self.http, self.config)
        self._transactions = AsyncTransaction(self.http, self.config)

    async def __aenter__(self):
        """Enter async context manager, performing login."""
        await self.auth.login()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Exit async context manager and close HTTP connection."""
        await self.http.close()

    @property
    def transactions(self) -> AsyncTransaction:
        """Access the AsyncTransaction resource."""
        return self._transactions

    @property
    def auth(self) -> AuthResource:
        """Access the Auth resource."""
        return self._auth
