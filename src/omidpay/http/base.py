from abc import ABC, abstractmethod
from typing import Any

class BaseHTTPClient(ABC):
    def __init__(self, base_url: str, timeout: str) -> None:
        self.base_url = base_url
        self.timeout = timeout

    @abstractmethod
    def post(self, path: str, data: [str, Any]) -> dict[str, Any]:
        ...
    @abstractmethod
    def close(self)-> None:
        ...
