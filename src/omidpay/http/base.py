"""Base HTTP client contract for OmidPay transports."""

from abc import ABC, abstractmethod
from typing import Any


class BaseHTTPClient(ABC):
    """Abstract base class for OmidPay HTTP clients."""

    def __init__(self, base_url: str, timeout: int, verify_ssl: bool = True) -> None:
        """Initialize the HTTP client with shared settings.

        :param base_url: Base URL for OmidPay REST services.
        :param timeout: Request timeout in seconds.
        :param verify_ssl: Whether to verify SSL certificates.
        """
        self.base_url = base_url
        self.timeout = timeout
        self.verify_ssl = verify_ssl

    @abstractmethod
    def post(self, path: str, *, json_data: dict[str, Any]) -> dict[str, Any]: ...
    @abstractmethod
    def close(self) -> None:
        """Release any network resources owned by the client."""
        ...
