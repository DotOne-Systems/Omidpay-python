from .base import BaseResource
from omidpay.exceptions import OmidPayException
from omidpay.models import BillInquiryRequest, BillInquiryResponse


class Bill(BaseResource):
    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    def inquiry(
        self,
        bill_id: str,
        pay_id: str,
        lang: str,
    ) -> BillInquiryResponse:
        """
        Bill inquiry service.
        """
        req = BillInquiryRequest(
            bill_id=bill_id,
            pay_id=pay_id,
            lang=lang,
        )

        payload = self._wrap(req.to_dict())
        resp = self._http.post("/BillInquiry", json=payload)

        result = BillInquiryResponse.from_dict(resp)
        if result.result != "ER_SUCCEED":
            raise OmidPayException(result.error_desc or result.result)

        return result


class AsyncBill(BaseResource):
    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    async def inquiry(
        self,
        bill_id: str,
        pay_id: str,
        lang: str,
    ) -> BillInquiryResponse:
        """
        Async bill inquiry service.
        """
        req = BillInquiryRequest(
            bill_id=bill_id,
            pay_id=pay_id,
            lang=lang,
        )

        payload = self._wrap(req.to_dict())
        resp = await self._http.post("/BillInquiry", json=payload)

        result = BillInquiryResponse.from_dict(resp)
        if result.result != "ER_SUCCEED":
            raise OmidPayException(result.error_desc or result.result)

        return result
