from decimal import Decimal
from datetime import datetime
from dataclasses import dataclass

@dataclass
class BaseResponse:
    result: str
    error_desc: str | None = None

@dataclass
class TokenResponseNoSign(BaseResponse):
    token: str | None = None
    expiration_date: datetime | None = None

class VerifyResponse(BaseResponse):
    refnum: str | None
    amount: Decimal | None



# @dataclass
# class LoginResponse:
#     result: str
#     session_id: str | None = None

#     @classmethod
#     def from_dict(cls, data: dict) -> "LoginResponse":
#         return cls(
#             result=data.get("Result"),
#             session_id=data.get("SessionId"),
#         )

# @dataclass
# class GenerateTransactionDataToSignResponse:
#     """
#     Response from generate transaction data to sign service.

#     :param result: Result code of the operation
#     :type result: str
#     :param data_to_sign: Data string to be signed by merchant
#     :type data_to_sign: str
#     :param unique_id: Unique ID for the data
#     :type unique_id: str
#     """
#     result: str
#     data_to_sign: str
#     unique_id: str

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data["Result"],
#             data_to_sign=data["DataToSign"],
#             unique_id=data["UniqueId"],
#         )


# @dataclass
# class GenerateNoSignedDataTokenResponse:
#     """
#     Response from generate token with no sign service.

#     :param result: Result code of the operation
#     :type result: str
#     :param token: Token string
#     :type token: str
#     :param expiration_date: Token expiration date
#     :type expiration_date: datetime
#     :param user_id: User ID associated with token
#     :type user_id: str
#     :param channel_id: Channel ID associated with token
#     :type channel_id: str
#     """
#     result: str
#     token: str
#     expiration_date: datetime
#     user_id: str
#     channel_id: str

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data["Result"],
#             token=data["Token"],
#             expiration_date=datetime.fromisoformat(
#                 data["ExpirationDate"]
#             ),
#             user_id=data["UserId"],
#             channel_id=data["ChannelId"],
#         )


# @dataclass
# class GenerateSignedDataTokenResponse:
#     """
#     Response from generate signed data token service.

#     :param result: Result code of the operation
#     :type result: str
#     :param token: Token string
#     :type token: str
#     :param expiration_date: Token expiration date
#     :type expiration_date: datetime
#     """
#     result: str
#     token: str
#     expiration_date: datetime

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data["Result"],
#             token=data["Token"],
#             expiration_date=datetime.fromisoformat(
#                 data["ExpirationDate"]
#             ),
#         )


# @dataclass
# class InquiryMerchantTokenResponse:
#     """
#     Response from inquiry merchant token service.

#     :param result: Result code
#     :type result: str
#     :param response_code: Response code from switch
#     :type response_code: str | None
#     :param approval_code: Approval code of transaction
#     :type approval_code: str | None
#     :param amount: Transaction amount
#     :type amount: Decimal | None
#     :param rrn: Reference number
#     :type rrn: str | None
#     :param trace: Trace number from switch
#     :type trace: int | None
#     :param discount_amount: Discount amount
#     :type discount_amount: Decimal | None
#     :param issuer_name: Card issuer name
#     :type issuer_name: str | None
#     :param card_holder_message: Cardholder message
#     :type card_holder_message: str | None
#     :param card_holder_error_desc: Cardholder error description
#     :type card_holder_error_desc: str | None
#     :param trans_date: Transaction date string
#     :type trans_date: str | None
#     :param mask_pan: Masked PAN
#     :type mask_pan: str | None
#     :param lang: Language
#     :type lang: str | None
#     """
#     result: str
#     response_code: str | None
#     approval_code: str | None
#     amount: Decimal | None
#     rrn: str | None
#     trace: int | None
#     discount_amount: Decimal | None
#     issuer_name: str | None
#     card_holder_message: str | None
#     card_holder_error_desc: str | None
#     trans_date: str | None
#     mask_pan: str | None
#     lang: str | None

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data.get("Result"),
#             response_code=data.get("ResponseCode"),
#             approval_code=data.get("ReferenceNum"),
#             amount=Decimal(data["Amount"]) if data.get("Amount") else None,
#             rrn=data.get("Rrn"),
#             trace=int(data["Trace"]) if data.get("Trace") else None,
#             discount_amount=(
#                 Decimal(data["DiscountAmount"])
#                 if data.get("DiscountAmount")
#                 else None
#             ),
#             issuer_name=data.get("IssuerName"),
#             card_holder_message=data.get("CardHolderMessage"),
#             card_holder_error_desc=data.get("CardHolderErrorDesc"),
#             trans_date=data.get("TransDate"),
#             mask_pan=data.get("MaskPan"),
#             lang=data.get("Lang"),
#         )


# @dataclass
# class VerifyMerchantTransResponse:
#     """
#     Response from verify merchant transaction service.

#     :param result: Result code
#     :type result: str
#     :param ref_num: Transaction reference number
#     :type ref_num: str | None
#     :param amount: Amount of transaction if successful
#     :type amount: Decimal | None
#     """
#     result: str
#     ref_num: str | None
#     amount: Decimal | None

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data.get("Result"),
#             ref_num=data.get("RefNum"),
#             amount=Decimal(data["Amount"]) if data.get("Amount") else None,
#         )


# @dataclass
# class ReverseMerchantTransResponse:
#     """
#     Response from reverse merchant transaction service.

#     :param result: Result code
#     :type result: str
#     :param ref_num: Transaction reference number
#     :type ref_num: str | None
#     :param amount: Amount refunded if successful
#     :type amount: Decimal | None
#     """
#     result: str
#     ref_num: str | None
#     amount: Decimal | None

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data.get("Result"),
#             ref_num=data.get("RefNum"),
#             amount=Decimal(data["Amount"]) if data.get("Amount") else None,
#         )


# @dataclass
# class TransactionDetail:
#     """
#     Detailed information about a transaction in report.

#     :param trans_type: Transaction type as integer
#     :type trans_type: int
#     :param switch_trace_no: Switch trace number
#     :type switch_trace_no: int
#     :param decide_req_type: Decide request type
#     :type decide_req_type: str | None
#     :param switch_ref_code: Switch reference code
#     :type switch_ref_code: str | None
#     :param switch_amount: Transaction amount
#     :type switch_amount: Decimal
#     :param switch_discount_amount: Discount amount
#     :type switch_discount_amount: Decimal | None
#     :param decide_status: Decide status
#     :type decide_status: str | None
#     :param decide_res_code: Decide response code
#     :type decide_res_code: str | None
#     :param acceptor_id: Acceptor ID
#     :type acceptor_id: str | None
#     :param reserve_number: Reserve number
#     :type reserve_number: str | None
#     :param goods_reference_id: Goods reference ID
#     :type goods_reference_id: str | None
#     :param bill_id: Bill ID
#     :type bill_id: str | None
#     :param pay_id: Pay ID
#     :type pay_id: str | None
#     :param bill_amount: Bill amount
#     :type bill_amount: Decimal | None
#     :param bill_inquiry_response_code: Bill inquiry response code
#     :type bill_inquiry_response_code: int | None
#     :param bill_inquiry_error_code: Bill inquiry error code
#     :type bill_inquiry_error_code: int | None
#     :param bill_type_desc: Bill type description
#     :type bill_type_desc: str | None
#     :param merchant_goods_reference_id: Merchant goods reference ID
#     :type merchant_goods_reference_id: str | None
#     """
#     trans_type: int
#     switch_trace_no: int
#     decide_req_type: str | None
#     switch_ref_code: str | None
#     switch_amount: Decimal
#     switch_discount_amount: Decimal | None
#     decide_status: str | None
#     decide_res_code: str | None
#     acceptor_id: str | None
#     reserve_number: str | None
#     goods_reference_id: str | None
#     bill_id: str | None
#     pay_id: str | None
#     bill_amount: Decimal | None
#     bill_inquiry_response_code: int | None
#     bill_inquiry_error_code: int | None
#     bill_type_desc: str | None
#     merchant_goods_reference_id: str | None

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             trans_type=data.get("transType"),
#             switch_trace_no=data.get("switchTraceNo"),
#             decide_req_type=data.get("decideReqType"),
#             switch_ref_code=data.get("switchRefCode"),
#             switch_amount=Decimal(data["switchAmount"]),
#             switch_discount_amount=Decimal(data["switchDiscountAmount"])
#             if data.get("switchDiscountAmount") else None,
#             decide_status=data.get("decideStatus"),
#             decide_res_code=data.get("decideResCode"),
#             acceptor_id=data.get("accptorId"),
#             reserve_number=data.get("reserveNumber"),
#             goods_reference_id=data.get("goodsReferenceId"),
#             bill_id=data.get("billId"),
#             pay_id=data.get("payId"),
#             bill_amount=Decimal(data["billAmount"])
#             if data.get("billAmount") else None,
#             bill_inquiry_response_code=data.get("billInquiryResponseCode"),
#             bill_inquiry_error_code=data.get("billInquiryErrorCode"),
#             bill_type_desc=data.get("billTypeDesc"),
#             merchant_goods_reference_id=data.get("merchantGoodsReferenceId"),
#         )


# @dataclass
# class TransactionReportResponse:
#     """
#     Response for transaction report request.

#     :param result: Result code
#     :type result: str
#     :param transactions: List of transaction details
#     :type transactions: list[TransactionDetail]
#     """
#     result: str
#     transactions: list[TransactionDetail]

#     @classmethod
#     def from_dict(cls, data: dict):
#         return cls(
#             result=data.get("Result"),
#             transactions=[
#                 TransactionDetail.from_dict(item)
#                 for item in data.get("transactionList", [])
#             ],
#         )


# class BillInquiryResponse(BaseModel):
#     """
#     Bill inquiry response model.

#     This model represents the response returned by the OmidPay bill inquiry
#     service. It includes bill details, payment information, and the result
#     status of the inquiry.

#     A successful response is indicated by ``result == "ER_SUCCEED"``.
#     In case of failure, error-related fields may be populated and should
#     be handled by the caller (typically by raising an exception at the
#     resource layer).

#     **Attributes**

#     * `result`: `str`
#       The result code returned by the service. Indicates whether the inquiry
#       was successful (e.g., ``"ER_SUCCEED"``).
#     * `bill_id`: `str` or `None`
#       The bill identifier associated with the inquiry.
#       Serialized as ``BillId``.
#     * `pay_id`: `str` or `None`
#       The payment identifier associated with the bill.
#       Serialized as ``PayId``.
#     * `amount`: `int` or `None`
#       The payable amount for the bill.
#       Serialized as ``Amount``.
#     * `service_desc`: `str` or `None`
#       A human-readable description of the bill service.
#       Serialized as ``ServiceDesc``.
#     * `logo_service`: `str` or `None`
#       A URL or identifier for the service logo.
#       Serialized as ``LogoService``.
#     * `error_desc`: `str` or `None`
#       A textual description of the error, if the inquiry failed.
#       Serialized as ``ErrorDesc`` as ``Amount``.
#     * `service_desc`: `str` or `None`
#       A human-readable description of the bill service.
#       Serialized as ``ServiceDesc``.
#     * `logo_service`: `str` or `None`
#       A URL or identifier for the service logo.
#       Serialized as ``LogoService``.
#     * `error_desc`: `str` or `None`
#       A textual description of the error, if the inquiry failed.
#       Serialized as ``ErrorDesc``.
#     * `code_response`: `str` or `None`
#       A service-specific response or error code.
#       Serialized as ``CodeRespon``.
#     """

#     result: str = field(metadata={"alias": "Result"})
#     bill_id: str | None = field(default=None, metadata={"alias": "BillId"})
#     pay_id: str | None = field(default=None, metadata={"alias": "PayId"})
#     amount: int | None = field(default=None, metadata={"alias": "Amount"})
#     service_desc: str | None = field(default=None, metadata={"alias": "ServiceDesc"})
#     logo_service: str | None = field(default=None, metadata={"alias": "LogoService"})
#     error_desc: str | None = field(default=None, metadata={"alias": "ErrorDesc"})
#     code_response: str | None = field(default=None, metadata={"alias": "CodeRespon"})
