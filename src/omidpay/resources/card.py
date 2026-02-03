"""Card resource for OmidPay.

Provides sync and async methods for managing stored cards.
"""

from .base import BaseResource
from omidpay.exceptions import (
    OmidPayException,
    ValidationError,
    error_resolver,
)
from omidpay.models import (
    GetCardInfoRequest,
    GetCardInfoResponse,

)
from omidpay.models.enums import ResponseCode


class Card(BaseResource):
    """Synchronous card resource."""

    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    def get_card_info(self, user_id: str) -> GetCardInfoResponse:
        if not user_id:
            raise ValidationError("user_id is required")

        req = GetCardInfoRequest(user_id=user_id)
        payload = self._wrap(req.to_payload())

        resp = self._http.post("/getCardInfo/", json_data=payload)
        try:
            result = GetCardInfoResponse.from_dict(resp)
        except Exception as exc:
            raise OmidPayException("Failed to parse get_card_info response") from exc

        if result.result != ResponseCode.SUCCESS.value:
            message = error_resolver(result.result) or result.error_desc
            raise OmidPayException(message, response_code=result.result)

        return result


class AsyncCard(BaseResource):
    """Asynchronous card resource."""

    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    async def get_card_info(self, user_id: str) -> GetCardInfoResponse:
        if not user_id:
            raise ValidationError("user_id is required")

        req = GetCardInfoRequest(user_id=user_id)
        payload = self._wrap(req.to_payload())

        resp = await self._http.post("/getCardInfo/", json_data=payload)
        try:
            result = GetCardInfoResponse.from_dict(resp)
        except Exception as exc:
            raise OmidPayException("Failed to parse get_card_info response") from exc

        if result.result != ResponseCode.SUCCESS.value:
            message = error_resolver(result.result) or result.error_desc
            raise OmidPayException(message, response_code=result.result)

        return result
