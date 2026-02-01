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
    """
    Synchronous client for OmidPay API.
    Provides access to authentication, bill, and transaction resources.
    """

    def __init__(self, config: OmidPayConfig):
        """Initialize the client with an OmidPay configuration.

        :param config: Client configuration containing credentials and options.
        """
        self.config = config
        self.http = SyncHTTPClient(base_url=config.base_url, timeout=config.timeout, verify_ssl=config.verify_ssl)
        self._auth = Auth(self.http, self.config)
        self._transactions = Transaction(self.http, self.config)
        self._bill = Bill(self.http, self.config)

    def __enter__(self):
        """Enter a context manager that auto-closes the HTTP session.

        :return: The client instance for use in a ``with`` block.
        """
        return self

    def __exit__(self, exc_type, exc, tb):
        """Close the HTTP session when exiting a context manager."""
        self.http.close()

    @property
    def transactions(self) -> Transaction:
        """Transaction resource for token generation and verification.

        :return: Transaction resource instance.
        """
        return self._transactions

    @property
    def auth(self) -> Auth:
        """Authentication resource for login and session handling.

        :return: Authentication resource instance.
        """
        return self._auth

    @property
    def bill(self) -> Bill:
        """Bill inquiry resource.

        :return: Bill inquiry resource instance.
        """
        return self._bill


class AsyncOmidPayClient:
    """Asynchronous client for the OmidPay API.

    Provides async context management to handle authentication and HTTP lifecycle.
    """

    def __init__(self, config: OmidPayConfig):
        """Initialize the async client with an OmidPay configuration.

        :param config: Client configuration containing credentials and options.
        """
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
        """Enter an async context manager that auto-closes the HTTP session.

        :return: The client instance for use in an ``async with`` block.
        """
        return self

    async def __aexit__(self, exc_type, exc, tb):
        """Close the async HTTP session when exiting a context manager."""
        await self.http.close()

    @property
    def transactions(self) -> AsyncTransaction:
        """Async transaction resource for token generation and verification.

        :return: Async transaction resource instance.
        """
        return self._transactions

    @property
    def auth(self) -> AsyncAuth:
        """Async authentication resource for login and session handling.

        :return: Async authentication resource instance.
        """
        return self._auth

    @property
    def bill(self) -> AsyncBill:
        """Async bill inquiry resource.

        :return: Async bill inquiry resource instance.
        """
        return self._bill
