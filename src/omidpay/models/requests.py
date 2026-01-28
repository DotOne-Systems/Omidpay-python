from decimal import Decimal
from datetime import datetime
from dataclasses import field, dataclass
from typing import TypedDict, NotRequired

from .base import BaseModel
from .enums import TransactionType, ApportionmentAccountType


# TypedDicts for API payload type safety
class GenerateTokenPayload(TypedDict):
    "Payload structure for generate_token_with_no_sign API call."""
    TransType: str
    ReserveNum: str
    Amount: str
    RedirectUrl: str
    TerminalId: NotRequired[str]
    ProductId: NotRequired[str]
    GoodsReferenceID: NotRequired[str]
    MerchatGoodReferenceID: NotRequired[str]
    MobileNo: NotRequired[str]
    Email: NotRequired[str]


class VerifyTransactionPayload(TypedDict):
    "Payload structure for verify_merchant_transaction API"
    Token: str
    RefNum: str

# @dataclass
# class LoginRequest(BaseModel):
#     username: str = field(metadata={"alias": "UserName"})
#     password: str = field(metadata={"alias": "Password"})
@dataclass
class WSContext:
    "WS context for authentication"

    UserId: str
    Password: str
    session_id: str | None = None

@dataclass
class GenerateTokenWithNoSignRequest(BaseModel):
    "Request to generate a token without signing"
    trans_type: TransactionType
    reserve_num: str
    amount: Decimal
    redirect_url: str
    terminal_id: str | None = None
    product_id: str | None = None
    goods_reference_id: str | None = None
    merchant_goods_reference_id: str | None = None
    mobile_no: str | None = None
    email: str | None = None


@dataclass
class VerifyMerchantTransRequest(BaseModel):
    "Request to verify a merchant transaction"
    token: str
    ref_num: str
    
# @dataclass
# class BillInfo(BaseModel):
#     """
#     Information about a single bill for a transaction.

#     :param bill_id: Bill identifier
#     :type bill_id: str
#     :param pay_id: Payment identifier
#     :type pay_id: str
#     :param amount: Bill amount
#     :type amount: Decimal
#     """
#     bill_id: str
#     pay_id: str
#     amount: Decimal


# @dataclass
# class KeyValue(BaseModel):
#     """
#     Key-value pair for additional transaction info.

#     :param key: Key name
#     :type key: str
#     :param value: Value
#     :type value: str
#     """
#     key: str
#     value: str

# @dataclass
# class ApportionmentAccount(BaseModel):
#     """
#     Apportionment account info for split payments.

#     :param account_iban: Account IBAN
#     :type account_iban: str
#     :param amount: Amount to apportion
#     :type amount: str
#     :param apportionment_account_type: Type of apportionment
#     :type apportionment_account_type: ApportionmentAccountType
#     :param settelment_pay_id: Optional settlement payment ID
#     :type settelment_pay_id: str | None
#     """
#     account_iban: str
#     amount: str
#     apportionment_account_type: ApportionmentAccountType
#     settelment_pay_id: str | None = None


# @dataclass
# class GenerateTransactionDataToSignRequest(BaseModel):
#     "Request for generating transaction token"
#     trans_type: TransactionType
#     reserve_num: str
#     amount: Decimal
#     redirect_url: str

#     terminal_id: str | None = None
#     product_id: str | None = None
#     mobile_no: str | None = None
#     email: str | None = None
#     goods_reference_id: str | None = None
#     merchat_goods_reference_id: str | None = None

#     bill_info_list: list[BillInfo] | None = None
#     additional_info_list: list[KeyValue] | None = None

#     thp_service_id: int | None = None
#     is_goverment_pay: bool | None = None

#     apportionment_account_list: list[ApportionmentAccount] | None = None
#     def to_payload(self) -> dict:
#         """
#         Convert the dataclass to a payload dictionary for API request.

#         :return: Dictionary payload for the API
#         :rtype: dict
#         """
#         data = {
#             "TransType": self.trans_type.value,
#             "ReserveNum": self.reserve_num,
#             "Amount": str(self.amount),
#             "RedirectUrl": self.redirect_url,
#         }

#         if self.terminal_id:
#             data["TerminalId"] = self.terminal_id

#         if self.product_id:
#             data["ProductId"] = self.product_id

#         if self.mobile_no:
#             data["MobileNo"] = self.mobile_no

#         if self.email:
#             data["Email"] = self.email

#         if self.goods_reference_id:
#             data["GoodsReferenceID"] = self.goods_reference_id

#         if self.merchat_goods_reference_id:
#             data["MerchatGoodReferenceID"] = self.merchat_goods_reference_id

#         if self.thp_service_id:
#             data["ThpServiceId"] = self.thp_service_id

#         if self.is_goverment_pay:
#             data["IsGovermentPay"] = self.is_goverment_pay

#         if self.bill_info_list:
#             data["BillInfoList"] = [
#                 {
#                     "BillId": b.bill_id,
#                     "PayId": b.pay_id,
#                     "Amount": str(b.amount),
#                 }
#                 for b in self.bill_info_list
#             ]

#         if self.additional_info_list:
#             data["AdditionalInfoList"] = [
#                 {"key": kv.key, "value": kv.value}
#                 for kv in self.additional_info_list
#             ]

#         if self.apportionment_account_list:
#             data["AdditionalInfoList"] = [
#                 {
#                     "AccountIBAN": a.account_iban,
#                     "Amount": a.amount,
#                     "ApportionmentAccountType": a.apportionment_account_type.value,
#                     "SettelmentPayID": a.settelment_pay_id
#                 }
#                 for a in self.apportionment_account_list
#             ]

#         return data


# @dataclass
# class GenerateSignedDataTokenRequest(BaseModel):
#     """
#     Request to generate a signed data token.

#     :param signature: Base64 signature string
#     :type signature: str
#     :param unique_id: Unique ID from data to sign
#     :type unique_id: str
#     """
#     signature: str
#     unique_id: str

#     def to_payload(self) -> dict:
#         """
#         Convert to API payload.

#         :return: Payload dictionary
#         :rtype: dict
#         """
#         return {
#             "Signature": self.signature,
#             "UniqueId": self.unique_id,
#         }


# @dataclass
# class GenerateTokenWithNoSignRequest(BaseModel):
#     "Request to generate a token without signing"
#     trans_type: TransactionType
#     reserve_num: str
#     amount: Decimal
#     redirect_url: str

#     terminal_id: str | None = None
#     product_id: str | None = None
#     goods_reference_id: str | None = None
#     merchant_goods_reference_id: str | None = None
#     mobile_no: str | None = None
#     email: str | None = None



# @dataclass
# class InquiryMerchantTokenRequest(BaseModel):
#     """
#     Request to inquire a merchant token.

#     :param token: Token string to inquire
#     :type token: str
#     """
#     token: str
#     def to_payload(self) -> dict:
#         """
#         Convert to payload.

#         :return: Dictionary payload
#         :rtype: dict
#         """
#         return {
#             "Token": self.token,
#         }


# @dataclass
# class VerifyMerchantTransRequest(BaseModel):
#     "Request to verify a merchant transaction"
#     token: str
#     ref_num: str

# @dataclass
# class SimpleVerifyMerchantTransRequest(BaseModel):
#     """
#     Request for simple verification of a transaction by reference number.

#     :param ref_num: Transaction reference number
#     :type ref_num: str
#     """
#     ref_num: str

#     def to_payload(self) -> dict:
#         """
#         Convert to payload.

#         :return: Dictionary payload
#         :rtype: dict
#         """
#         return {
#             "RefNum": self.ref_num,
#         }


# @dataclass
# class ReverseMerchantTransRequest(BaseModel):
#     """
#     Request to reverse a merchant transaction.

#     :param token: Merchant token
#     :type token: str
#     :param ref_num: Transaction reference number
#     :type ref_num: str
#     """
#     token: str
#     ref_num: str

#     def to_payload(self) -> dict:
#         """
#         Convert to payload.

#         :return: Dictionary payload
#         :rtype: dict
#         """
#         return {
#             "Token": self.token,
#             "RefNum": self.ref_num,
#         }


# @dataclass
# class TransactionReportRequest(BaseModel):
#     """
#     Request for transaction report.

#     :param offset: Start offset for report
#     :type offset: int
#     :param length: Number of records
#     :type length: int
#     :param min_amount: Optional minimum amount filter
#     :type min_amount: Decimal | None
#     :param max_amount: Optional maximum amount filter
#     :type max_amount: Decimal | None
#     :param switch_trace_no: Optional switch trace number filter
#     :type switch_trace_no: str | None
#     :param reference_id: Optional reference ID filter
#     :type reference_id: str | None
#     :param reserve_number: Optional reserve number filter
#     :type reserve_number: str | None
#     :param time_min: Optional start date filter
#     :type time_min: datetime | None
#     :param time_max: Optional end date filter
#     :type time_max: datetime | None
#     :param bill_id: Optional bill ID filter
#     :type bill_id: str | None
#     :param pay_id: Optional pay ID filter
#     :type pay_id: str | None
#     :param bill_amount: Optional bill amount filter
#     :type bill_amount: Decimal | None
#     """
#     offset: int
#     length: int

#     min_amount: Decimal | None = None
#     max_amount: Decimal | None = None
#     switch_trace_no: str | None = None
#     reference_id: str | None = None
#     reserve_number: str | None = None
#     time_min: datetime | None = None
#     time_max: datetime | None = None
#     bill_id: str | None = None
#     pay_id: str | None = None
#     bill_amount: Decimal | None = None

#     def to_payload(self) -> dict:
#         """
#         Convert to API payload dictionary.

#         :return: Dictionary payload for API request
#         :rtype: dict
#         """
#         payload = {
#             "offset": self.offset,
#             "length": self.length,
#         }

#         if self.min_amount is not None:
#             payload["minAmount"] = self.min_amount
#         if self.max_amount is not None:
#             payload["maxAmount"] = self.max_amount
#         if self.switch_trace_no:
#             payload["switchTraceNo"] = self.switch_trace_no
#         if self.reference_id:
#             payload["referenceId"] = self.reference_id
#         if self.reserve_number:
#             payload["reserveNumber"] = self.reserve_number
#         if self.time_min:
#             payload["timeMin"] = self.time_min.isoformat()
#         if self.time_max:
#             payload["timeMax"] = self.time_max.isoformat()
#         if self.bill_id:
#             payload["billId"] = self.bill_id
#         if self.pay_id:
#             payload["payId"] = self.pay_id
#         if self.bill_amount is not None:
#             payload["billAmount"] = self.bill_amount

#         return payload


# class BillInquiryRequest(BaseModel):
#     """
#     Bill inquiry request model.

#     This model represents the payload sent to the OmidPay bill inquiry
#     service. It contains the required identifiers needed to retrieve
#     bill and payment information.

#     **Attributes**

#     * `bill_id`: `str`
#       The unique bill identifier issued by the billing authority.
#       This field is serialized as ``BillId`` in the request payload.
#     * `pay_id`: `str`
#       The payment identifier associated with the bill.
#       This field is serialized as ``PayId`` in the request payload.
#     * `lang`: `str`, optional
#       The response language code. Defaults to ``"fa"``.
#       This field is serialized as ``Lang`` in the request payload.
#     """

#     bill_id: str = field(metadata={"alias": "BillId"})
#     pay_id: str = field(metadata={"alias": "PayId"})
#     lang: str = field(default="fa", metadata={"alias": "Lang"})