from .base import BaseResource
from omidpay.exceptions import OmidPayException
from omidpay.models import BillInquiryRequest, BillInquiryResponse


class Bill(BaseResource):
    """
    Synchronous bill inquiry resource for OmidPay.

    This class provides methods for performing bill inquiries using
    bill and payment identifiers.
    """

    def __init__(self, http, config):
        """
        Initialize Bill resource.

        :param http: HTTP client instance
        :param config: OmidPay configuration object
        """
        super().__init__(config)
        self._http = http

    def inquiry(
        self,
        bill_id: str,
        pay_id: str,
        lang: str,
    ) -> BillInquiryResponse:
        """
        **Description**
        Performs a bill inquiry using the provided bill and payment identifiers.
        This service retrieves bill details and payment status from OmidPay.

        **Parameters**

        * `bill_id`: `str`
          The unique bill identifier issued by the billing authority.
        * `pay_id`: `str`
          The payment identifier associated with the bill.
        * `lang`: `str`
          The response language code (e.g., ``"fa"``, ``"en"``).

        **Returns**
        `BillInquiryResponse`
        A response object containing bill details, payment information,
        and the inquiry result status.

        **Raises**

        * `OmidPayException`:
          If the inquiry request fails or the response result is not successful.
          The exception message is derived from the response error description
          or result code.
        """
        req = BillInquiryRequest(
            bill_id=bill_id,
            pay_id=pay_id,
            lang=lang,
        )

        payload = self._wrap(req.to_payload())
        resp = self._http.post("/BillInquiry/", json=payload)

        result = BillInquiryResponse.from_dict(resp)
        if result.result != "ER_SUCCEED":
            raise OmidPayException(result.error_desc or result.result)

        return result


class AsyncBill(BaseResource):
    """
    Asynchronous bill inquiry resource for OmidPay.

    This class provides async-compatible methods for performing bill
    inquiries using bill and payment identifiers.
    """

    def __init__(self, http, config):
        """
        Initialize AsyncBill resource.

        :param http: Async HTTP client instance
        :param config: OmidPay configuration object
        """
        super().__init__(config)
        self._http = http

    async def inquiry(
        self,
        bill_id: str,
        pay_id: str,
        lang: str,
    ) -> BillInquiryResponse:
        """
        **Description**
        Asynchronously performs a bill inquiry using the provided bill and
        payment identifiers. This service retrieves bill details and payment
        status from OmidPay without blocking the event loop.

        **Parameters**

        * `bill_id`: `str`
          The unique bill identifier issued by the billing authority.
        * `pay_id`: `str`
          The payment identifier associated with the bill.
        * `lang`: `str`
          The response language code (e.g., ``"fa"``, ``"en"``).

        **Returns**
        `BillInquiryResponse`
        A response object containing bill details, payment information,
        and the inquiry result status.

        **Raises**

        * `OmidPayException`:
          If the inquiry request fails or the response result is not successful.
          The exception message is derived from the response error description
          or result code.
        """
        req = BillInquiryRequest(
            bill_id=bill_id,
            pay_id=pay_id,
            lang=lang,
        )

        payload = self._wrap(req.to_payload())
        resp = await self._http.post("/BillInquiry/", json=payload)

        result = BillInquiryResponse.from_dict(resp)
        if result.result != "ER_SUCCEED":
            raise OmidPayException(result.error_desc or result.result)

        return result
