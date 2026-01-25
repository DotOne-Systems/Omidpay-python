from src.omidpay.resources import BaseResource
from src.omidpay.models import (
    GenerateTransactionDataToSignRequest,
    GenerateTransactionDataToSignResponse,
    GenerateSignedDataTokenRequest,
    GenerateSignedDataTokenResponse,
    InquiryMerchantTokenRequest,
    InquiryMerchantTokenResponse,
    VerifyMerchantTransRequest,
    VerifyMerchantTransResponse,
    ReverseMerchantTransRequest,
    ReverseMerchantTransResponse,
    TransactionReportRequest,
    TransactionReportResponse,
    SimpleVerifyMerchantTransRequest,
    GenerateTokenWithNoSignRequest,
    GenerateNoSignedDataTokenResponse
)


class Transaction(BaseResource):
    """
    Synchronous transaction resource for OmidPay.

    Provides methods to create transactions, generate tokens, verify, reverse, and fetch reports.
    """
    def __init__(self, http, config):
        """
        Initialize Transaction resource.

        :param http: HTTP client instance
        :param config: OmidPay configuration object
        """
        super().__init__(config)
        self._http = http

    def generate_data_to_sign(
        self,
        request: GenerateTransactionDataToSignRequest,
    ) -> GenerateTransactionDataToSignResponse:
        """
        Generate transaction data to sign for creating a payment.

        :param request: Request object with transaction details
        :type request: GenerateTransactionDataToSignRequest
        :return: Response containing data to sign and unique ID
        :rtype: GenerateTransactionDataToSignResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/refpayment/RestServices/mts/generateTransactionDataToSign/",
            json=payload,
        )

        return GenerateTransactionDataToSignResponse.from_dict(response)

    def generate_signed_data_token(
            self,
            request: GenerateSignedDataTokenRequest,
    ) -> GenerateSignedDataTokenResponse:
        """
        Generate a signed data token after signing transaction data.

        :param request: Request containing signed data and unique ID
        :type request: GenerateSignedDataTokenRequest
        :return: Response containing token and expiration
        :rtype: GenerateSignedDataTokenResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/generateSignedDataToken/",
            json=payload,
        )

        return GenerateSignedDataTokenResponse.from_dict(response)

    def inquiry_merchant_token(
        self,
        request: InquiryMerchantTokenRequest,
    ) -> InquiryMerchantTokenResponse:
        """
        Inquire the status of a merchant token.

        :param request: Request containing the token to inquire
        :type request: InquiryMerchantTokenRequest
        :return: Response with token status and transaction details
        :rtype: InquiryMerchantTokenResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/inquiryMerchantToken/",
            json=payload,
        )

        return InquiryMerchantTokenResponse.from_dict(response)

    def verify_merchant_transaction(
            self,
            request: VerifyMerchantTransRequest,
    ) -> VerifyMerchantTransResponse:
        """
        Verify a merchant transaction with the payment gateway.

        :param request: Request containing token and reference number
        :type request: VerifyMerchantTransRequest
        :return: Response with verification result
        :rtype: VerifyMerchantTransResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    def simple_verify_merchant_transaction(
            self,
            request: SimpleVerifyMerchantTransRequest,
    ) -> VerifyMerchantTransResponse:
        """
        Simple verification of a merchant transaction (alias to verify_merchant_transaction).

        :param request: Request containing token and reference number
        :type request: SimpleVerifyMerchantTransRequest
        :return: Response with verification result
        :rtype: VerifyMerchantTransResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    def reverse_merchant_transaction(
            self,
            request: ReverseMerchantTransRequest,
    ) -> ReverseMerchantTransResponse:
        """
        Reverse a completed merchant transaction.

        :param request: Request containing token and reference number
        :type request: ReverseMerchantTransRequest
        :return: Response with reversal result
        :rtype: ReverseMerchantTransResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/reverseMerchantTrans/",
            json=payload,
        )

        return ReverseMerchantTransResponse.from_dict(response)

    def get_transaction_report(
            self,
            request: TransactionReportRequest,
    ) -> TransactionReportResponse:
        """
        Get transaction report for a merchant or user.

        :param request: Request containing report filters
        :type request: TransactionReportRequest
        :return: Response containing transaction report list
        :rtype: TransactionReportResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/getTransactionReport/",
            json=payload,
        )

        return TransactionReportResponse.from_dict(response)

    def generate_token_with_no_sign(
        self,
        request: GenerateTokenWithNoSignRequest,
    ) -> GenerateNoSignedDataTokenResponse:
        """
        Generate a token without signing step.

        :param request: Request containing transaction details
        :type request: GenerateTokenWithNoSignRequest
        :return: Response containing token and expiration
        :rtype: GenerateNoSignedDataTokenResponse
        """
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/generateTokenWithNoSign/",
            json=payload,
        )

        return GenerateNoSignedDataTokenResponse.from_dict(response)


class AsyncTransaction(BaseResource):
    """
    Asynchronous transaction resource for OmidPay.

    Provides async versions of transaction methods for non-blocking execution.
    """
    def __init__(self, http, config):
        """
        Initialize AsyncTransaction resource.

        :param http: Async HTTP client instance
        :param config: OmidPay configuration object
        """
        super().__init__(config)
        self._http = http

    async def generate_data_to_sign(
        self,
        request: GenerateTransactionDataToSignRequest,
    ) -> GenerateTransactionDataToSignResponse:
        """
        Async generate transaction data to sign.

        :param request: Request object with transaction details
        :type request: GenerateTransactionDataToSignRequest
        :return: Response containing data to sign and unique ID
        :rtype: GenerateTransactionDataToSignResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/refpayment/RestServices/mts/generateTransactionDataToSign/",
            json=payload,
        )

        return GenerateTransactionDataToSignResponse.from_dict(response)

    async def generate_signed_data_token(
            self,
            request: GenerateSignedDataTokenRequest,
    ) -> GenerateSignedDataTokenResponse:
        """
        Async generate signed data token after signing.

        :param request: Request containing signed data and unique ID
        :type request: GenerateSignedDataTokenRequest
        :return: Response containing token and expiration
        :rtype: GenerateSignedDataTokenResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/generateSignedDataToken/",
            json=payload,
        )

        return GenerateSignedDataTokenResponse.from_dict(response)

    async def inquiry_merchant_token(
        self,
        request: InquiryMerchantTokenRequest,
    ) -> InquiryMerchantTokenResponse:
        """
        Async inquiry of merchant token status.

        :param request: Request containing the token to inquire
        :type request: InquiryMerchantTokenRequest
        :return: Response with token status and transaction details
        :rtype: InquiryMerchantTokenResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/inquiryMerchantToken/",
            json=payload,
        )

        return InquiryMerchantTokenResponse.from_dict(response)

    async def verify_merchant_transaction(
            self,
            request: VerifyMerchantTransRequest,
    ) -> VerifyMerchantTransResponse:
        """
        Async verify merchant transaction.

        :param request: Request containing token and reference number
        :type request: VerifyMerchantTransRequest
        :return: Response with verification result
        :rtype: VerifyMerchantTransResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    async def simple_verify_merchant_transaction(
            self,
            request: SimpleVerifyMerchantTransRequest,
    ) -> VerifyMerchantTransResponse:
        """
        Async simple verification of merchant transaction (alias).

        :param request: Request containing token and reference number
        :type request: SimpleVerifyMerchantTransRequest
        :return: Response with verification result
        :rtype: VerifyMerchantTransResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    async def reverse_merchant_transaction(
            self,
            request: ReverseMerchantTransRequest,
    ) -> ReverseMerchantTransResponse:
        """
        Async reverse a completed merchant transaction.

        :param request: Request containing token and reference number
        :type request: ReverseMerchantTransRequest
        :return: Response with reversal result
        :rtype: ReverseMerchantTransResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/reverseMerchantTrans/",
            json=payload,
        )

        return ReverseMerchantTransResponse.from_dict(response)

    async def get_transaction_report(
            self,
            request: TransactionReportRequest,
    ) -> TransactionReportResponse:
        """
        Async get transaction report.

        :param request: Request containing report filters
        :type request: TransactionReportRequest
        :return: Response containing transaction report list
        :rtype: TransactionReportResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/getTransactionReport/",
            json=payload,
        )

        return TransactionReportResponse.from_dict(response)

    async def generate_token_with_no_sign(
        self,
        request: GenerateTokenWithNoSignRequest,
    ) -> GenerateNoSignedDataTokenResponse:
        """
        Async generate token without signing step.

        :param request: Request containing transaction details
        :type request: GenerateTokenWithNoSignRequest
        :return: Response containing token and expiration
        :rtype: GenerateNoSignedDataTokenResponse
        """
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/generateTokenWithNoSign/",
            json=payload,
        )

        return GenerateNoSignedDataTokenResponse.from_dict(response)
