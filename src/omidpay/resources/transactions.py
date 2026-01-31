"""Transaction resources for OmidPay token and verification flows."""

from decimal import Decimal

from .base import BaseResource
from omidpay.models.enums import TransactionType
from omidpay.models.requests import (
    GenerateTokenWithNoSignRequest,
    VerifyMerchantTransRequest,
)
from omidpay.models.responses import (
    TokenResponseNoSign,
    VerifyMerchantTransResponse,
)


class Transaction(BaseResource):
    """
    Synchronous transaction resource for OmidPay.

    Core methods:
    - generate_token_with_no_sign
    - verify_merchant_transaction
    """

    def __init__(self, http, config):
        """Create the transaction resource with an HTTP client and config."""
        super().__init__(config)
        self._http = http

    def generate_token_with_no_sign(
        self,
        trans_type: TransactionType,
        reserve_num: str,
        amount: Decimal,
        redirect_url: str,
        terminal_id: str | None = None,
        product_id: str | None = None,
        goods_reference_id: str | None = None,
        merchant_goods_reference_id: str | None = None,
        mobile_no: str | None = None,
        email: str | None = None,
    ) -> TokenResponseNoSign:
        """Generate a transaction token without signing.

        :param trans_type: Transaction type.
        :param reserve_num: Merchant reserve number for the transaction.
        :param amount: Transaction amount.
        :param redirect_url: Redirect URL after payment.
        :param terminal_id: Optional terminal identifier.
        :param product_id: Optional product identifier.
        :param goods_reference_id: Optional goods reference ID.
        :param merchant_goods_reference_id: Optional merchant goods reference ID.
        :param mobile_no: Optional customer mobile number.
        :param email: Optional customer email address.
        :return: Token response containing the token and expiration date.
        :raises APIException: If the API indicates a failed request.
        """
        request = GenerateTokenWithNoSignRequest(
            trans_type=trans_type,
            reserve_num=reserve_num,
            merchant_id=self.config.merchant_id,
            amount=amount,
            redirect_url=redirect_url,
            terminal_id=terminal_id,
            product_id=product_id,
            goods_reference_id=goods_reference_id,
            merchant_goods_reference_id=merchant_goods_reference_id,
            mobile_no=mobile_no,
            email=email,
        )
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/generateTokenWithNoSign/",
            json_data=payload,
        )
        self._check_response(response)
        return TokenResponseNoSign.from_dict(response)

    def verify_merchant_transaction(
        self,
        token: str,
        ref_num: str,
    ) -> VerifyMerchantTransResponse:
        """Verify a merchant transaction by token and reference number.

        :param token: Token obtained from a previous payment request.
        :param ref_num: Reference number returned by the payment gateway.
        :return: Verification response containing amount and status.
        :raises APIException: If the API indicates a failed request.
        """
        request = VerifyMerchantTransRequest(token=token, ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/verifyMerchantTrans/",
            json_data=payload,
        )
        self._check_response(response)
        return VerifyMerchantTransResponse.from_dict(response)


class AsyncTransaction(BaseResource):
    """
    Asynchronous transaction resource for OmidPay.

    Core methods:
    - generate_token_with_no_sign
    - verify_merchant_transaction
    """

    def __init__(self, http, config):
        """Create the async transaction resource with an HTTP client and config."""
        super().__init__(config)
        self._http = http

    async def generate_token_with_no_sign(
        self,
        trans_type: TransactionType,
        reserve_num: str,
        amount: Decimal,
        redirect_url: str,
        terminal_id: str | None = None,
        product_id: str | None = None,
        goods_reference_id: str | None = None,
        merchant_goods_reference_id: str | None = None,
        mobile_no: str | None = None,
        email: str | None = None,
    ) -> TokenResponseNoSign:
        """Generate a transaction token without signing asynchronously.

        :param trans_type: Transaction type.
        :param reserve_num: Merchant reserve number for the transaction.
        :param amount: Transaction amount.
        :param redirect_url: Redirect URL after payment.
        :param terminal_id: Optional terminal identifier.
        :param product_id: Optional product identifier.
        :param goods_reference_id: Optional goods reference ID.
        :param merchant_goods_reference_id: Optional merchant goods reference ID.
        :param mobile_no: Optional customer mobile number.
        :param email: Optional customer email address.
        :return: Token response containing the token and expiration date.
        :raises APIException: If the API indicates a failed request.
        """
        request = GenerateTokenWithNoSignRequest(
            trans_type=trans_type,
            reserve_num=reserve_num,
            merchant_id=self.config.merchant_id,
            amount=amount,
            redirect_url=redirect_url,
            terminal_id=terminal_id,
            product_id=product_id,
            goods_reference_id=goods_reference_id,
            merchant_goods_reference_id=merchant_goods_reference_id,
            mobile_no=mobile_no,
            email=email,
        )
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/generateTokenWithNoSign/",
            json_data=payload,
        )
        self._check_response(response)
        return TokenResponseNoSign.from_dict(response)

    async def verify_merchant_transaction(
        self,
        token: str,
        ref_num: str,
    ) -> VerifyMerchantTransResponse:
        """Verify a merchant transaction asynchronously.

        :param token: Token obtained from a previous payment request.
        :param ref_num: Reference number returned by the payment gateway.
        :return: Verification response containing amount and status.
        :raises APIException: If the API indicates a failed request.
        """
        request = VerifyMerchantTransRequest(token=token, ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/verifyMerchantTrans/",
            json_data=payload,
        )
        self._check_response(response)
        return VerifyMerchantTransResponse.from_dict(response)
