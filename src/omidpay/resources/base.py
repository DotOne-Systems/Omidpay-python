"Base API resource class"

from datetime import datetime
from omidpay import OmidPayConfig
from omidpay.models.enums import ResponseCode
from omidpay.exceptions import APIException


class BaseResource:
    def __init__(self, config: OmidPayConfig) -> None:
        self.config = config

    def _build_context(self) -> dict:
        "Build WSContext for OmidPay API calls. SessionId if available, otherwise return credentials"
        if self.config.session_id:
            return {"WSContext": {"SessionId": self.config.session_id}}

        return {
            "WSContext": {
                "UserId": self.config.username,
                "Password": self.config.password,
            }
        }

    def _check_response(self, response: dict) -> None:
        result = response.get("Result", "")
        success_codes = {ResponseCode.SUCCESS.value, "erSucceed"}
        if result not in success_codes:
            error_desc = response.get("ErrorDesc", "")
            raise APIException(
                f"API request failed: {result} - {error_desc}",
                response_code=result,
            )

    def _wrap(self, request_payload: dict) -> dict:
        return {**self._build_context(), **request_payload}

    def _parse_date(self, date_str: str | None) -> datetime | None:
        """Parse ISO date string from API response."""
        if not date_str:
            return None
        try:
            # Handle both ISO format and formats with 'Z'
            return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            return None
