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
    DeleteCardInfoRequest,
    SaveDeleteCardResponse,
)
from omidpay.models.enums import ResponseCode


class Card(BaseResource):
    """Synchronous card resource."""

    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    def delete_card_info(
        self,
        card_holder_id: str,
        card_pan: str,
    ) -> SaveDeleteCardResponse:
        if not card_holder_id or not card_pan:
            raise ValidationError("card_holder_id and card_pan are required")

        req = DeleteCardInfoRequest(card_holder_id=card_holder_id, card_pan=card_pan)
        payload = self._wrap(req.to_payload())

        resp = self._http.post("/deleteCardInfo/", json_data=payload)
        try:
            result = SaveDeleteCardResponse.from_dict(resp)
        except Exception as exc:
            raise OmidPayException("Failed to parse delete_card_info response") from exc

        if result.result != ResponseCode.SUCCESS.value:
            message = error_resolver(result.result) or result.error_desc
            raise OmidPayException(message, response_code=result.result)

        return result


class AsyncCard(BaseResource):
    """Asynchronous card resource."""

    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    async def delete_card_info(
        self,
        card_holder_id: str,
        card_pan: str,
    ) -> SaveDeleteCardResponse:
        if not card_holder_id or not card_pan:
            raise ValidationError("card_holder_id and card_pan are required")

        req = DeleteCardInfoRequest(card_holder_id=card_holder_id, card_pan=card_pan)
        payload = self._wrap(req.to_payload())

        resp = await self._http.post("/deleteCardInfo/", json_data=payload)
        try:
            result = SaveDeleteCardResponse.from_dict(resp)
        except Exception as exc:
            raise OmidPayException("Failed to parse delete_card_info response") from exc

        if result.result != ResponseCode.SUCCESS.value:
            message = error_resolver(result.result) or result.error_desc
            raise OmidPayException(message, response_code=result.result)

        return result
