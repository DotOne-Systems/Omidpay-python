from abc import ABC, abstractmethod
from typing import Any


class BaseHTTPClient(ABC):
    def __init__(self, base_url: str, timeout: int, verify_ssl: bool = True) -> None:
        self.base_url = base_url
        self.timeout = timeout
        self.verify_ssl = verify_ssl

    @abstractmethod
    def post(self, path: str, *, json: dict[str, Any]) -> dict[str, Any]: ...
    @abstractmethod
    def close(self) -> None: ...
