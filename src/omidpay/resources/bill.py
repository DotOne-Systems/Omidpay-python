"""Bill inquiry resources for OmidPay."""

from .base import BaseResource
from omidpay.exceptions import OmidPayException, error_resolver
from omidpay.models import BillInquiryRequest, BillInquiryResponse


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
        lang: str,
    ) -> BillInquiryResponse:
        """Perform a bill inquiry using bill and payment identifiers.

        :param bill_id: Unique bill identifier issued by the billing authority.
        :param pay_id: Payment identifier associated with the bill.
        :param lang: Response language code (e.g., ``"fa"``, ``"en"``).
        :return: Bill inquiry response with bill and payment details.
        :raises OmidPayException: If the inquiry result is not successful.
        """
        req = BillInquiryRequest(
            bill_id=bill_id,
            pay_id=pay_id,
            lang=lang,
        )

        payload = self._wrap(req.to_payload())
        resp = self._http.post("/BillInquiry/", json_data=payload)

        result = BillInquiryResponse.from_dict(resp)
        if result.result != "erSucceed":
            message = error_resolver(result.result)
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
        lang: str,
    ) -> BillInquiryResponse:
        """Perform a bill inquiry asynchronously.

        :param bill_id: Unique bill identifier issued by the billing authority.
        :param pay_id: Payment identifier associated with the bill.
        :param lang: Response language code (e.g., ``"fa"``, ``"en"``).
        :return: Bill inquiry response with bill and payment details.
        :raises OmidPayException: If the inquiry result is not successful.
        """
        req = BillInquiryRequest(
            bill_id=bill_id,
            pay_id=pay_id,
            lang=lang,
        )

        payload = self._wrap(req.to_payload())
        resp = await self._http.post("/BillInquiry/", json_data=payload)

        result = BillInquiryResponse.from_dict(resp)
        if result.result != "erSucceed":
            message = error_resolver(result.result, result.error_desc)
            raise OmidPayException(message, response_code=result.result)

        return result
