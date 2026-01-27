from decimal import Decimal
from datetime import datetime

from .base import BaseResource
from omidpay.models import (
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
    GenerateNoSignedDataTokenResponse,
    BillInfo,
    ApportionmentAccount,
    KeyValue,
    TransactionType,
)


class Transaction(BaseResource):
    """
    Synchronous transaction resource for OmidPay.

    This class provides methods for handling synchronous transactions, such as:
    - Creating payments
    - Generating tokens
    - Verifying transactions
    - Reversing transactions
    - Fetching transaction reports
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
            trans_type: TransactionType,
            reserve_num: str,
            amount: Decimal,
            redirect_url: str,
            terminal_id: str | None = None,
            product_id: str | None = None,
            mobile_no: str | None = None,
            email: str | None = None,
            goods_reference_id: str | None = None,
            merchat_goods_reference_id: str | None = None,
            bill_info_list: list[dict] | None = None,
            additional_info_list: list[dict] | None = None,
            thp_service_id: int | None = None,
            is_goverment_pay: bool | None = None,
            apportionment_account_list: list[dict] | None = None,
    ) -> GenerateTransactionDataToSignResponse:
        """
        **Description**
        Generates the necessary transaction data required for signing a payment. This method prepares all the details needed to process the transaction, which can later be used to complete the payment flow.

        **Parameters**

        * `trans_type`: `TransactionType`
          The type of transaction (e.g., payment, refund, etc.). This is required to determine the nature of the payment.
        * `reserve_num`: `str`
          A unique number to identify the transaction. Used to track and reference the transaction.
        * `amount`: `Decimal`
          The amount of money for the transaction. Must be a positive decimal.
        * `redirect_url`: `str`
          The URL to which the user will be redirected after the transaction is complete.
        * `terminal_id`: `str` or `None`, optional
          An identifier for the terminal initiating the transaction. Useful in multi-terminal environments.
        * `product_id`: `str` or `None`, optional
          The ID of the product involved in the transaction.
        * `mobile_no`: `str` or `None`, optional
          The customer's mobile number. Used for contacting the customer about the transaction.
        * `email`: `str` or `None`, optional
          The customer's email address. Useful for sending receipts or transaction updates.
        * `goods_reference_id`: `str` or `None`, optional
          A reference ID for the goods involved in the transaction.
        * `merchat_goods_reference_id`: `str` or `None`, optional
          A merchant-specific reference for the goods involved.
        * `bill_info_list`: `list[dict]` or `None`, optional
          A list of bill information. If provided, should be a list of dictionaries where each dictionary contains: `bill_id`, `pay_id`, and `amount`.
        * `additional_info_list`: `list[dict]` or `None`, optional
          A list of additional key-value pairs to include extra transaction details.
        * `thp_service_id`: `int` or `None`, optional
          The ID of the third-party service associated with this transaction.
        * `is_goverment_pay`: `bool` or `None`, optional
          A flag indicating whether the transaction involves a government payment.
        * `apportionment_account_list`: `list[dict]` or `None`, optional
          A list of accounts receiving a share of the payment. Each item in the list should contain an `account_iban`, `amount`, and `apportionment_account_type` (e.g., `APPORTION` or `SETTLEMENT`).

        **Returns**
        `GenerateTransactionDataToSignResponse`
        A response containing the data to sign and a unique identifier for the transaction.

        **Raises**

        * `ValueError`: If any required fields are missing or contain invalid data.
        """
        bill_info_objects = [
            BillInfo(**bill_info) for bill_info in (bill_info_list or [])
        ]
        additional_info_objects = [
            KeyValue(**kv) for kv in (additional_info_list or [])
        ]
        apportionment_account_objects = [
            ApportionmentAccount(**account) for account in (apportionment_account_list or [])
        ]

        request = GenerateTransactionDataToSignRequest(
            trans_type=trans_type,
            reserve_num=reserve_num,
            amount=amount,
            redirect_url=redirect_url,
            terminal_id=terminal_id,
            product_id=product_id,
            mobile_no=mobile_no,
            email=email,
            goods_reference_id=goods_reference_id,
            merchat_goods_reference_id=merchat_goods_reference_id,
            bill_info_list=bill_info_objects,
            additional_info_list=additional_info_objects,
            thp_service_id=thp_service_id,
            is_goverment_pay=is_goverment_pay,
            apportionment_account_list=apportionment_account_objects,
        )

        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/refpayment/RestServices/mts/generateTransactionDataToSign/",
            json=payload,
        )

        return GenerateTransactionDataToSignResponse.from_dict(response)

    def generate_signed_data_token(
        self,
        signature: str,
        unique_id: str
    ) -> GenerateSignedDataTokenResponse:
        """
        **Description**
        Generates a signed data token after the transaction data has been signed. The signed data token is used to finalize the transaction and provide proof of authenticity.

        **Parameters**

        * `signature`: `str`
          The base64-encoded signature string generated from the transaction data.
        * `unique_id`: `str`
          A unique identifier for the data to sign, provided during the transaction data preparation phase.

        **Returns**
        `GenerateSignedDataTokenResponse`
        A response containing the signed data token and its expiration time.
        """
        request = GenerateSignedDataTokenRequest(signature=signature, unique_id=unique_id)
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/generateSignedDataToken/",
            json=payload,
        )

        return GenerateSignedDataTokenResponse.from_dict(response)

    def inquiry_merchant_token(
        self,
        token: str
    ) -> InquiryMerchantTokenResponse:
        """
        **Description**
        Inquires about the status of a merchant token, which represents an authenticated session for a merchant.

        **Parameters**

        * `token`: `str`
          The token string to inquire about.

        **Returns**
        `InquiryMerchantTokenResponse`
        An inquiry response containing the status of the token and any associated transaction details.
        """
        request = InquiryMerchantTokenRequest(token=token)
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/inquiryMerchantToken/",
            json=payload,
        )

        return InquiryMerchantTokenResponse.from_dict(response)

    def verify_merchant_transaction(
        self,
        token: str,
        ref_num: str
    ) -> VerifyMerchantTransResponse:
        """
        **Description**
        Verifies a merchant transaction to ensure its validity and that the payment was processed successfully.

        **Parameters**

        * `token`: `str`
          The merchant's token.
        * `ref_num`: `str`
          The transaction reference number, used to identify the specific transaction.

        **Returns**
        `VerifyMerchantTransResponse`
        A response indicating whether the transaction was successfully verified.
        """
        request = VerifyMerchantTransRequest(token=token, ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    def simple_verify_merchant_transaction(
        self,
        ref_num: str
    ) -> VerifyMerchantTransResponse:
        """
        **Description**
        Verifies a merchant transaction to ensure its validity and that the payment was processed successfully.

        **Parameters**

        - `ref_num`: `str`
          The transaction reference number, used to identify the specific transaction.

        **Returns**
        `VerifyMerchantTransResponse`
        A response indicating whether the transaction was successfully verified.
        """
        request = SimpleVerifyMerchantTransRequest(ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    def reverse_merchant_transaction(
        self,
        token: str,
        ref_num: str
    ) -> ReverseMerchantTransResponse:
        """
        **Description**
        Reverses a completed merchant transaction. This could be due to an error or refund request.

        **Parameters**

        * `token`: `str`
          The merchant token.
        * `ref_num`: `str`
          The reference number of the transaction to reverse.

        **Returns**
        `ReverseMerchantTransResponse`
        A response containing the result of the reversal request.
        """
        request = ReverseMerchantTransRequest(token=token, ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    def get_transaction_report(
        self,
        offset: int,
        length: int,
        min_amount: Decimal = None,
        max_amount: Decimal = None,
        switch_trace_no: str = None,
        reference_id: str = None,
        reserve_number: str = None,
        time_min: datetime = None,
        time_max: datetime = None,
        bill_id: str = None,
        pay_id: str = None,
        bill_amount: Decimal = None
    ) -> TransactionReportResponse:
        """
        **Description**
        Retrieves a transaction report, either for a merchant or a user, based on specific filters and pagination settings.

        **Parameters**

        * `offset`: `int`
          The starting point for the report data (for pagination).
        * `length`: `int`
          The number of records to return.
        * `min_amount`: `Decimal`, optional
          A minimum transaction amount filter.
        * `max_amount`: `Decimal`, optional
          A maximum transaction amount filter.
        * `switch_trace_no`: `str`, optional
          A filter for the switch trace number.
        * `reference_id`: `str`, optional
          A filter for the transaction reference ID.
        * `reserve_number`: `str`, optional
          A filter for the reserve number.
        * `time_min`: `datetime`, optional
          A filter for the earliest transaction date.
        * `time_max`: `datetime`, optional
          A filter for the latest transaction date.
        * `bill_id`: `str`, optional
          A filter for the bill ID.
        * `pay_id`: `str`, optional
          A filter for the payment ID.
        * `bill_amount`: `Decimal`, optional
          A filter for the bill amount.

        **Returns**
        `TransactionReportResponse`
        A response containing the filtered transaction report data.
        """
        request = TransactionReportRequest(
            offset=offset,
            length=length,
            min_amount=min_amount,
            max_amount=max_amount,
            switch_trace_no=switch_trace_no,
            reference_id=reference_id,
            reserve_number=reserve_number,
            time_min=time_min,
            time_max=time_max,
            bill_id=bill_id,
            pay_id=pay_id,
            bill_amount=bill_amount
        )
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/getTransactionReport/",
            json=payload,
        )

        return TransactionReportResponse.from_dict(response)

    def generate_token_with_no_sign(
        self,
        trans_type: TransactionType,
        reserve_num: str,
        amount: Decimal,
        redirect_url: str,
        terminal_id: str = None,
        product_id: str = None,
        goods_reference_id: str = None,
        merchant_goods_reference_id: str = None,
        mobile_no: str = None,
        email: str = None
    ) -> GenerateNoSignedDataTokenResponse:
        """
        **Description**
        Generates a token without the need for signing. This token can be used for processing payments without an additional signing step.

        **Parameters**

        * `trans_type`: `TransactionType`
          The type of the transaction.
        * `reserve_num`: `str`
          The unique reserve number for the transaction.
        * `amount`: `Decimal`
          The amount to be processed.
        * `redirect_url`: `str`
          The URL for redirection after the transaction.
        * `terminal_id`: `str` or `None`, optional
          Terminal identifier for the transaction.
        * `product_id`: `str` or `None`, optional
          Product ID for the transaction.
        * `goods_reference_id`: `str` or `None`, optional
          Goods reference ID.
        * `merchant_goods_reference_id`: `str` or `None`, optional
          Merchant reference ID.
        * `mobile_no`: `str` or `None`, optional
          Customer’s mobile number.
        * `email`: `str` or `None`, optional
          Customer’s email address.

        **Returns**
        `GenerateNoSignedDataTokenResponse`
        A response containing the token and its expiration details.
        """
        request = GenerateTokenWithNoSignRequest(
            trans_type=trans_type,
            reserve_num=reserve_num,
            amount=amount,
            redirect_url=redirect_url,
            terminal_id=terminal_id,
            product_id=product_id,
            goods_reference_id=goods_reference_id,
            merchant_goods_reference_id=merchant_goods_reference_id,
            mobile_no=mobile_no,
            email=email
        )
        payload = self._wrap(request.to_payload())

        response = self._http.post(
            "/ref-payment/RestServices/mts/generateTokenWithNoSign/",
            json=payload,
        )

        return GenerateNoSignedDataTokenResponse.from_dict(response)


class AsyncTransaction(BaseResource):
    """
    Asynchronous transaction resource for OmidPay.

    This class provides methods for handling synchronous transactions, such as:
    - Creating payments
    - Generating tokens
    - Verifying transactions
    - Reversing transactions
    - Fetching transaction reports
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
            trans_type: TransactionType,
            reserve_num: str,
            amount: Decimal,
            redirect_url: str,
            terminal_id: str | None = None,
            product_id: str | None = None,
            mobile_no: str | None = None,
            email: str | None = None,
            goods_reference_id: str | None = None,
            merchat_goods_reference_id: str | None = None,
            bill_info_list: list[dict] | None = None,
            additional_info_list: list[dict] | None = None,
            thp_service_id: int | None = None,
            is_goverment_pay: bool | None = None,
            apportionment_account_list: list[dict] | None = None,
    ) -> GenerateTransactionDataToSignResponse:
        """
        **Description**
        Generates the necessary transaction data required for signing a payment. This method prepares all the details needed to process the transaction, which can later be used to complete the payment flow.

        **Parameters**

        * `trans_type`: `TransactionType`
          The type of transaction (e.g., payment, refund, etc.). This is required to determine the nature of the payment.
        * `reserve_num`: `str`
          A unique number to identify the transaction. Used to track and reference the transaction.
        * `amount`: `Decimal`
          The amount of money for the transaction. Must be a positive decimal.
        * `redirect_url`: `str`
          The URL to which the user will be redirected after the transaction is complete.
        * `terminal_id`: `str` or `None`, optional
          An identifier for the terminal initiating the transaction. Useful in multi-terminal environments.
        * `product_id`: `str` or `None`, optional
          The ID of the product involved in the transaction.
        * `mobile_no`: `str` or `None`, optional
          The customer's mobile number. Used for contacting the customer about the transaction.
        * `email`: `str` or `None`, optional
          The customer's email address. Useful for sending receipts or transaction updates.
        * `goods_reference_id`: `str` or `None`, optional
          A reference ID for the goods involved in the transaction.
        * `merchat_goods_reference_id`: `str` or `None`, optional
          A merchant-specific reference for the goods involved.
        * `bill_info_list`: `list[dict]` or `None`, optional
          A list of bill information. If provided, should be a list of dictionaries where each dictionary contains: `bill_id`, `pay_id`, and `amount`.
        * `additional_info_list`: `list[dict]` or `None`, optional
          A list of additional key-value pairs to include extra transaction details.
        * `thp_service_id`: `int` or `None`, optional
          The ID of the third-party service associated with this transaction.
        * `is_goverment_pay`: `bool` or `None`, optional
          A flag indicating whether the transaction involves a government payment.
        * `apportionment_account_list`: `list[dict]` or `None`, optional
          A list of accounts receiving a share of the payment. Each item in the list should contain an `account_iban`, `amount`, and `apportionment_account_type` (e.g., `APPORTION` or `SETTLEMENT`).

        **Returns**
        `GenerateTransactionDataToSignResponse`
        A response containing the data to sign and a unique identifier for the transaction.

        **Raises**

        * `ValueError`: If any required fields are missing or contain invalid data.
        """
        bill_info_objects = [
            BillInfo(**bill_info) for bill_info in (bill_info_list or [])
        ]
        additional_info_objects = [
            KeyValue(**kv) for kv in (additional_info_list or [])
        ]
        apportionment_account_objects = [
            ApportionmentAccount(**account) for account in (apportionment_account_list or [])
        ]

        request = GenerateTransactionDataToSignRequest(
            trans_type=trans_type,
            reserve_num=reserve_num,
            amount=amount,
            redirect_url=redirect_url,
            terminal_id=terminal_id,
            product_id=product_id,
            mobile_no=mobile_no,
            email=email,
            goods_reference_id=goods_reference_id,
            merchat_goods_reference_id=merchat_goods_reference_id,
            bill_info_list=bill_info_objects,
            additional_info_list=additional_info_objects,
            thp_service_id=thp_service_id,
            is_goverment_pay=is_goverment_pay,
            apportionment_account_list=apportionment_account_objects,
        )
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/refpayment/RestServices/mts/generateTransactionDataToSign/",
            json=payload,
        )

        return GenerateTransactionDataToSignResponse.from_dict(response)

    async def generate_signed_data_token(
        self,
        signature: str,
        unique_id: str
    ) -> GenerateSignedDataTokenResponse:
        """
        **Description**
        Generates a signed data token after the transaction data has been signed. The signed data token is used to finalize the transaction and provide proof of authenticity.

        **Parameters**

        * `signature`: `str`
          The base64-encoded signature string generated from the transaction data.
        * `unique_id`: `str`
          A unique identifier for the data to sign, provided during the transaction data preparation phase.

        **Returns**
        `GenerateSignedDataTokenResponse`
        A response containing the signed data token and its expiration time.
        """
        request = GenerateSignedDataTokenRequest(signature=signature, unique_id=unique_id)
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/generateSignedDataToken/",
            json=payload,
        )

        return GenerateSignedDataTokenResponse.from_dict(response)

    async def inquiry_merchant_token(
        self,
        token: str
    ) -> InquiryMerchantTokenResponse:
        """
        **Description**
        Inquires about the status of a merchant token, which represents an authenticated session for a merchant.

        **Parameters**

        * `token`: `str`
          The token string to inquire about.

        **Returns**
        `InquiryMerchantTokenResponse`
        An inquiry response containing the status of the token and any associated transaction details.
        """
        request = InquiryMerchantTokenRequest(token=token)
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/inquiryMerchantToken/",
            json=payload,
        )

        return InquiryMerchantTokenResponse.from_dict(response)

    async def verify_merchant_transaction(
        self,
        token: str,
        ref_num: str
    ) -> VerifyMerchantTransResponse:
        """
        **Description**
        Verifies a merchant transaction to ensure its validity and that the payment was processed successfully.

        **Parameters**

        * `token`: `str`
          The merchant's token.
        * `ref_num`: `str`
          The transaction reference number, used to identify the specific transaction.

        **Returns**
        `VerifyMerchantTransResponse`
        A response indicating whether the transaction was successfully verified.
        """
        request = VerifyMerchantTransRequest(token=token, ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    async def simple_verify_merchant_transaction(
        self,
        ref_num: str
    ) -> VerifyMerchantTransResponse:
        """
        **Description**
        Verifies a merchant transaction to ensure its validity and that the payment was processed successfully.

        **Parameters**

        - `ref_num`: `str`
          The transaction reference number, used to identify the specific transaction.

        **Returns**
        `VerifyMerchantTransResponse`
        A response indicating whether the transaction was successfully verified.
        """
        request = SimpleVerifyMerchantTransRequest(ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/verifyMerchantTrans/",
            json=payload,
        )

        return VerifyMerchantTransResponse.from_dict(response)

    async def reverse_merchant_transaction(
        self,
        token: str,
        ref_num: str
    ) -> ReverseMerchantTransResponse:
        """
        **Description**
        Reverses a completed merchant transaction. This could be due to an error or refund request.

        **Parameters**

        * `token`: `str`
          The merchant token.
        * `ref_num`: `str`
          The reference number of the transaction to reverse.

        **Returns**
        `ReverseMerchantTransResponse`
        A response containing the result of the reversal request.
        """
        request = ReverseMerchantTransRequest(token=token, ref_num=ref_num)
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/reverseMerchantTrans/",
            json=payload,
        )

        return ReverseMerchantTransResponse.from_dict(response)

    async def get_transaction_report(
        self,
        offset: int,
        length: int,
        min_amount: Decimal = None,
        max_amount: Decimal = None,
        switch_trace_no: str = None,
        reference_id: str = None,
        reserve_number: str = None,
        time_min: datetime = None,
        time_max: datetime = None,
        bill_id: str = None,
        pay_id: str = None,
        bill_amount: Decimal = None
    ) -> TransactionReportResponse:
        """
        **Description**
        Retrieves a transaction report, either for a merchant or a user, based on specific filters and pagination settings.

        **Parameters**

        * `offset`: `int`
          The starting point for the report data (for pagination).
        * `length`: `int`
          The number of records to return.
        * `min_amount`: `Decimal`, optional
          A minimum transaction amount filter.
        * `max_amount`: `Decimal`, optional
          A maximum transaction amount filter.
        * `switch_trace_no`: `str`, optional
          A filter for the switch trace number.
        * `reference_id`: `str`, optional
          A filter for the transaction reference ID.
        * `reserve_number`: `str`, optional
          A filter for the reserve number.
        * `time_min`: `datetime`, optional
          A filter for the earliest transaction date.
        * `time_max`: `datetime`, optional
          A filter for the latest transaction date.
        * `bill_id`: `str`, optional
          A filter for the bill ID.
        * `pay_id`: `str`, optional
          A filter for the payment ID.
        * `bill_amount`: `Decimal`, optional
          A filter for the bill amount.

        **Returns**
        `TransactionReportResponse`
        A response containing the filtered transaction report data.
        """
        request = TransactionReportRequest(
            offset=offset,
            length=length,
            min_amount=min_amount,
            max_amount=max_amount,
            switch_trace_no=switch_trace_no,
            reference_id=reference_id,
            reserve_number=reserve_number,
            time_min=time_min,
            time_max=time_max,
            bill_id=bill_id,
            pay_id=pay_id,
            bill_amount=bill_amount
        )
        payload = self._wrap(request.to_payload())
        response = await self._http.post(
            "/ref-payment/RestServices/mts/getTransactionReport/",
            json=payload,
        )

        return TransactionReportResponse.from_dict(response)

    async def generate_token_with_no_sign(
        self,
        trans_type: TransactionType,
        reserve_num: str,
        amount: Decimal,
        redirect_url: str,
        terminal_id: str = None,
        product_id: str = None,
        goods_reference_id: str = None,
        merchant_goods_reference_id: str = None,
        mobile_no: str = None,
        email: str = None
    ) -> GenerateNoSignedDataTokenResponse:
        """
        **Description**
        Generates a token without the need for signing. This token can be used for processing payments without an additional signing step.

        **Parameters**

        * `trans_type`: `TransactionType`
          The type of the transaction.
        * `reserve_num`: `str`
          The unique reserve number for the transaction.
        * `amount`: `Decimal`
          The amount to be processed.
        * `redirect_url`: `str`
          The URL for redirection after the transaction.
        * `terminal_id`: `str` or `None`, optional
          Terminal identifier for the transaction.
        * `product_id`: `str` or `None`, optional
          Product ID for the transaction.
        * `goods_reference_id`: `str` or `None`, optional
          Goods reference ID.
        * `merchant_goods_reference_id`: `str` or `None`, optional
          Merchant reference ID.
        * `mobile_no`: `str` or `None`, optional
          Customer’s mobile number.
        * `email`: `str` or `None`, optional
          Customer’s email address.

        **Returns**
        `GenerateNoSignedDataTokenResponse`
        A response containing the token and its expiration details.
        """
        request = GenerateTokenWithNoSignRequest(
            trans_type=trans_type,
            reserve_num=reserve_num,
            amount=amount,
            redirect_url=redirect_url,
            terminal_id=terminal_id,
            product_id=product_id,
            goods_reference_id=goods_reference_id,
            merchant_goods_reference_id=merchant_goods_reference_id,
            mobile_no=mobile_no,
            email=email
        )
        payload = self._wrap(request.to_payload())

        response = await self._http.post(
            "/ref-payment/RestServices/mts/generateTokenWithNoSign/",
            json=payload,
        )

        return GenerateNoSignedDataTokenResponse.from_dict(response)
