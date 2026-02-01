"""Shared base class for OmidPay API resources."""

from datetime import datetime
from omidpay import OmidPayConfig
from omidpay.models.enums import ResponseCode
from omidpay.exceptions import APIException, error_resolver


class BaseResource:
    """Common helper methods for OmidPay API resources."""

    def __init__(self, config: OmidPayConfig) -> None:
        """Initialize the resource with shared configuration.

        :param config: Client configuration with credentials and options.
        """
        self.config = config

    def _build_context(self) -> dict:
        """Build the WSContext block for API calls.

        :return: WSContext payload with session or credential values.
        """
        if self.config.session_id:
            return {"WSContext": {"SessionId": self.config.session_id}}

        return {
            "WSContext": {
                "UserId": self.config.username,
                "Password": self.config.password,
            }
        }

    def _check_response(self, response: dict) -> None:
        """Raise APIException when the response result is not successful.

        :param response: Raw API response payload.
        :raises APIException: When the API indicates a failure.
        """
        result = response.get("Result", "")
        success_codes = {ResponseCode.SUCCESS.value, "erSucceed"}
        if result not in success_codes:
            error_desc = response.get("ErrorDesc") or response.get("Message")
            resolved_message = error_resolver(result, error_desc)
            raise APIException(
                f"API request failed: {result} - {resolved_message}",
                response_code=result,
            )

    def _wrap(self, request_payload: dict) -> dict:
        """Merge WSContext with a request payload.

        :param request_payload: Request fields for the API endpoint.
        :return: Combined WSContext and request payload.
        """
        return {**self._build_context(), **request_payload}

    def _parse_date(self, date_str: str | None) -> datetime | None:
        """Parse an ISO date string from API responses.

        :param date_str: ISO8601 date string (possibly with a trailing ``Z``).
        :return: Parsed ``datetime`` or ``None`` when parsing fails.
        """
        if not date_str:
            return None
        try:
            # Handle both ISO format and formats with 'Z'
            return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            return None
