"""Bill inquiry resources for OmidPay."""

from .base import BaseResource
from omidpay.exceptions import OmidPayException, error_resolver, ValidationError
from omidpay.models import BillInquiryRequest, BillInquiryResponse
from omidpay.models.enums import ResponseCode


class Bill(BaseResource):
    """
    Synchronous bill inquiry resource for OmidPay.

    This class provides methods for performing bill inquiries using
    bill and payment identifiers.
    """

    def __init__(self, http, config):
        """Initialize Bill resource.

        :param http: Synchronous HTTP client instance.
        :param config: Client configuration with credentials and options.
        """
        super().__init__(config)
        self._http = http

    def inquiry(
        self,
        bill_id: str,
        pay_id: str,
        lang: str | None,
    ) -> BillInquiryResponse:
        """Perform a bill inquiry using bill and payment identifiers.

        :param bill_id: Unique bill identifier issued by the billing authority.
        :param pay_id: Payment identifier associated with the bill.
        :param lang: Response language code (e.g., ``"fa"``, ``"en"``).
        :return: Bill inquiry response with bill and payment details.
        :raises OmidPayException: If the inquiry result is not successful.
        """
        if not bill_id:
            raise ValidationError("bill_id is required", response_code="BILL_ID_NOT_PROVIDED")
        if not pay_id:
            raise ValidationError("pay_id is required", response_code="PAY_ID_NOT_PROVIDED")
        if lang is not None and lang not in ("fa", "en"):
            raise ValidationError("lang must be either 'fa', 'en' or None", response_code="INVALID_LANG")
        req = BillInquiryRequest(bill_id=bill_id, pay_id=pay_id, lang=lang)

        payload = self._wrap(req.to_payload())
        resp = self._http.post("/inquiryBill/", json_data=payload)

        try:
            result = BillInquiryResponse.from_dict(resp)
        except Exception as exc:
            raise OmidPayException("Failed to parse inquiryBill response") from exc

        if result.result != ResponseCode.SUCCESS.value:
            message = error_resolver(result.result, result.error_desc)
            raise OmidPayException(message, response_code=result.result)

        return result


class AsyncBill(BaseResource):
    """
    Asynchronous bill inquiry resource for OmidPay.

    This class provides async-compatible methods for performing bill
    inquiries using bill and payment identifiers.
    """

    def __init__(self, http, config):
        """Initialize AsyncBill resource.

        :param http: Async HTTP client instance.
        :param config: Client configuration with credentials and options.
        """
        super().__init__(config)
        self._http = http

    async def inquiry(
        self,
        bill_id: str,
        pay_id: str,
        lang: str | None = "fa",
    ) -> BillInquiryResponse:
        """Perform a bill inquiry asynchronously.

        :param bill_id: Unique bill identifier issued by the billing authority.
        :param pay_id: Payment identifier associated with the bill.
        :param lang: Response language code (e.g., ``"fa"``, ``"en"``).
        :return: Bill inquiry response with bill and payment details.
        :raises OmidPayException: If the inquiry result is not successful.
        """
        if not bill_id:
            raise ValidationError("bill_id is required", response_code="BILL_ID_NOT_PROVIDED")
        if not pay_id:
            raise ValidationError("pay_id is required", response_code="PAY_ID_NOT_PROVIDED")
        if lang is not None and lang not in ("fa", "en"):
            raise ValidationError("lang must be either 'fa', 'en' or None", response_code="INVALID_LANG")
        req = BillInquiryRequest(bill_id=bill_id, pay_id=pay_id, lang=lang)

        payload = self._wrap(req.to_payload())
        resp = await self._http.post("/inquiryBill/", json_data=payload)

        try:
            result = BillInquiryResponse.from_dict(resp)
        except Exception as exc:
            raise OmidPayException("Failed to parse inquiryBill response", response_code="PARSING_FAILED") from exc

        if result.result != ResponseCode.SUCCESS.value:
            message = error_resolver(result.result, result.error_desc)
            raise OmidPayException(message, response_code=result.result)

        return result
