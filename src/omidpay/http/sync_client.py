"""Synchronous HTTP client used by OmidPay resources."""

from typing import Any

import requests

from .base import BaseHTTPClient
from omidpay.exceptions import APIException


class SyncHTTPClient(BaseHTTPClient):
    """Synchronous HTTP client."""

    def __init__(self, base_url, timeout, verify_ssl=True):
        """Create a requests-based HTTP client.

        :param base_url: Base URL for OmidPay REST services.
        :param timeout: Request timeout in seconds.
        :param verify_ssl: Whether to verify SSL certificates.
        """
        super().__init__(base_url, timeout, verify_ssl)
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def post(self, path: str, *, json_data: dict[str, Any]) -> dict[str, Any]:
        """POST JSON data and return the parsed JSON response.

        :param path: Endpoint path relative to the base URL.
        :param json_data: JSON payload to send to the API.
        :return: Parsed JSON response payload.
        :raises APIException: If the API returns invalid JSON or non-200 status.
        """
        try:
            url = f"{self.base_url}{path}"
            response = self.session.post(url, json=json_data, timeout=self.timeout, verify=self.verify_ssl)
        except requests.exceptions.ConnectTimeout as e:
            raise e
        except requests.exceptions.ConnectionError as e:
            raise e

        status_code = response.status_code
        try:
            payload = response.json()
        except ValueError as exc:
            raise APIException(
                f"Invalid JSON response from API (HTTP {status_code}).",
                response_code=str(status_code),
            ) from exc

        if status_code != 200:
            error_desc = ""
            if isinstance(payload, dict):
                error_desc = payload.get("ErrorDesc") or payload.get("Message") or ""
            message = f"HTTP {status_code} returned from API."
            if error_desc:
                message = f"{message} {error_desc}"
            raise APIException(message, response_code=str(status_code))

        if not isinstance(payload, dict):
            raise APIException(
                "Unexpected response format from API.",
                response_code=str(status_code),
            )

        return payload

    def close(self) -> None:
        """Close the underlying requests session."""
        return self.session.close()
