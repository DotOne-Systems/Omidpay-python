from decimal import Decimal
from datetime import datetime
from dataclasses import field, dataclass

from .base import BaseModel
from .enums import TransactionType, ApportionmentAccountType

@dataclass
class LoginRequest(BaseModel):
    username: str = field(metadata={"alias": "UserName"})
    password: str = field(metadata={"alias": "Password"})


@dataclass
class BillInfo(BaseModel):
    """
    Information about a single bill for a transaction.

    :param bill_id: Bill identifier
    :type bill_id: str
    :param pay_id: Payment identifier
    :type pay_id: str
    :param amount: Bill amount
    :type amount: Decimal
    """
    bill_id: str
    pay_id: str
    amount: Decimal


@dataclass
class KeyValue(BaseModel):
    """
    Key-value pair for additional transaction info.

    :param key: Key name
    :type key: str
    :param value: Value
    :type value: str
    """
    key: str
    value: str

@dataclass
class ApportionmentAccount(BaseModel):
    """
    Apportionment account info for split payments.

    :param account_iban: Account IBAN
    :type account_iban: str
    :param amount: Amount to apportion
    :type amount: str
    :param apportionment_account_type: Type of apportionment
    :type apportionment_account_type: ApportionmentAccountType
    :param settelment_pay_id: Optional settlement payment ID
    :type settelment_pay_id: str | None
    """
    account_iban: str
    amount: str
    apportionment_account_type: ApportionmentAccountType
    settelment_pay_id: str | None = None


@dataclass
class GenerateTransactionDataToSignRequest(BaseModel):
    """
    Request to generate transaction data for signing.

    :param trans_type: Transaction type
    :type trans_type: TransactionType
    :param reserve_num: Reserve number for the transaction
    :type reserve_num: str
    :param amount: Transaction amount
    :type amount: Decimal
    :param redirect_url: URL to redirect after payment
    :type redirect_url: str
    :param terminal_id: Optional terminal ID
    :type terminal_id: str | None
    :param product_id: Optional product ID
    :type product_id: str | None
    :param mobile_no: Optional customer mobile
    :type mobile_no: str | None
    :param email: Optional customer email
    :type email: str | None
    :param goods_reference_id: Optional goods reference ID
    :type goods_reference_id: str | None
    :param merchat_goods_reference_id: Optional merchant goods reference ID
    :type merchat_goods_reference_id: str | None
    :param bill_info_list: Optional list of bills
    :type bill_info_list: list[BillInfo] | None
    :param additional_info_list: Optional additional key-value info
    :type additional_info_list: list[KeyValue] | None
    :param thp_service_id: Optional THP service ID
    :type thp_service_id: int | None
    :param is_goverment_pay: Optional government pay flag
    :type is_goverment_pay: bool | None
    :param apportionment_account_list: Optional list of apportionment accounts
    :type apportionment_account_list: list[ApportionmentAccount] | None
    """
    trans_type: TransactionType
    reserve_num: str
    amount: Decimal
    redirect_url: str

    terminal_id: str | None = None
    product_id: str | None = None
    mobile_no: str | None = None
    email: str | None = None
    goods_reference_id: str | None = None
    merchat_goods_reference_id: str | None = None

    bill_info_list: list[BillInfo] | None = None
    additional_info_list: list[KeyValue] | None = None

    thp_service_id: int | None = None
    is_goverment_pay: bool | None = None

    apportionment_account_list: list[ApportionmentAccount] | None = None
    def to_payload(self) -> dict:
        """
        Convert the dataclass to a payload dictionary for API request.

        :return: Dictionary payload for the API
        :rtype: dict
        """
        data = {
            "TransType": self.trans_type.value,
            "ReserveNum": self.reserve_num,
            "Amount": str(self.amount),
            "RedirectUrl": self.redirect_url,
        }

        if self.terminal_id:
            data["TerminalId"] = self.terminal_id

        if self.product_id:
            data["ProductId"] = self.product_id

        if self.mobile_no:
            data["MobileNo"] = self.mobile_no

        if self.email:
            data["Email"] = self.email

        if self.goods_reference_id:
            data["GoodsReferenceID"] = self.goods_reference_id

        if self.merchat_goods_reference_id:
            data["MerchatGoodReferenceID"] = self.merchat_goods_reference_id

        if self.thp_service_id:
            data["ThpServiceId"] = self.thp_service_id

        if self.is_goverment_pay:
            data["IsGovermentPay"] = self.is_goverment_pay

        if self.bill_info_list:
            data["BillInfoList"] = [
                {
                    "BillId": b.bill_id,
                    "PayId": b.pay_id,
                    "Amount": str(b.amount),
                }
                for b in self.bill_info_list
            ]

        if self.additional_info_list:
            data["AdditionalInfoList"] = [
                {"key": kv.key, "value": kv.value}
                for kv in self.additional_info_list
            ]

        if self.apportionment_account_list:
            data["AdditionalInfoList"] = [
                {
                    "AccountIBAN": a.account_iban,
                    "Amount": a.amount,
                    "ApportionmentAccountType": a.apportionment_account_type.value,
                    "SettelmentPayID": a.settelment_pay_id
                }
                for a in self.apportionment_account_list
            ]

        return data


@dataclass
class GenerateSignedDataTokenRequest(BaseModel):
    """
    Request to generate a signed data token.

    :param signature: Base64 signature string
    :type signature: str
    :param unique_id: Unique ID from data to sign
    :type unique_id: str
    """
    signature: str
    unique_id: str

    def to_payload(self) -> dict:
        """
        Convert to API payload.

        :return: Payload dictionary
        :rtype: dict
        """
        return {
            "Signature": self.signature,
            "UniqueId": self.unique_id,
        }


@dataclass
class GenerateTokenWithNoSignRequest(BaseModel):
    """
    Request to generate a token without signing.

    :param trans_type: Transaction type
    :type trans_type: TransactionType
    :param reserve_num: Reserve number
    :type reserve_num: str
    :param amount: Transaction amount
    :type amount: Decimal
    :param redirect_url: Redirect URL after payment
    :type redirect_url: str
    :param terminal_id: Optional terminal ID
    :type terminal_id: str | None
    :param product_id: Optional product ID
    :type product_id: str | None
    :param goods_reference_id: Optional goods reference ID
    :type goods_reference_id: str | None
    :param merchant_goods_reference_id: Optional merchant goods reference ID
    :type merchant_goods_reference_id: str | None
    :param mobile_no: Optional customer mobile
    :type mobile_no: str | None
    :param email: Optional customer email
    :type email: str | None
    """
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


    def to_payload(self) -> dict:
        """
        Convert to API payload for no-sign token generation.

        :return: Payload dictionary
        :rtype: dict
        """
        payload = {
            "TransType": self.trans_type.value,
            "ReserveNum": self.reserve_num,
            "Amount": self.amount,
            "RedirectUrl": self.redirect_url,
        }

        if self.terminal_id is not None:
            payload["TerminalId"] = self.terminal_id
        if self.product_id is not None:
            payload["ProductId"] = self.product_id
        if self.goods_reference_id:
            payload["GoodsReferenceID"] = self.goods_reference_id
        if self.merchant_goods_reference_id:
            payload["MerchatGoodReferenceID"] = self.merchant_goods_reference_id
        if self.mobile_no:
            payload["MobileNo"] = self.mobile_no
        if self.email:
            payload["Email"] = self.email

        return payload


@dataclass
class InquiryMerchantTokenRequest(BaseModel):
    """
    Request to inquire a merchant token.

    :param token: Token string to inquire
    :type token: str
    """
    token: str
    def to_payload(self) -> dict:
        """
        Convert to payload.

        :return: Dictionary payload
        :rtype: dict
        """
        return {
            "Token": self.token,
        }


@dataclass
class VerifyMerchantTransRequest(BaseModel):
    """
    Request to verify a merchant transaction.

    :param token: Merchant token
    :type token: str
    :param ref_num: Transaction reference number
    :type ref_num: str
    """
    token: str
    ref_num: str

    def to_payload(self) -> dict:
        """
        Convert to payload.

        :return: Dictionary payload
        :rtype: dict
        """
        return ({
            "Token": self.token,
            "RefNum": self.ref_num,
        })


@dataclass
class SimpleVerifyMerchantTransRequest(BaseModel):
    """
    Request for simple verification of a transaction by reference number.

    :param ref_num: Transaction reference number
    :type ref_num: str
    """
    ref_num: str

    def to_payload(self) -> dict:
        """
        Convert to payload.

        :return: Dictionary payload
        :rtype: dict
        """
        return {
            "RefNum": self.ref_num,
        }


@dataclass
class ReverseMerchantTransRequest(BaseModel):
    """
    Request to reverse a merchant transaction.

    :param token: Merchant token
    :type token: str
    :param ref_num: Transaction reference number
    :type ref_num: str
    """
    token: str
    ref_num: str

    def to_payload(self) -> dict:
        """
        Convert to payload.

        :return: Dictionary payload
        :rtype: dict
        """
        return {
            "Token": self.token,
            "RefNum": self.ref_num,
        }


@dataclass
class TransactionReportRequest(BaseModel):
    """
    Request for transaction report.

    :param offset: Start offset for report
    :type offset: int
    :param length: Number of records
    :type length: int
    :param min_amount: Optional minimum amount filter
    :type min_amount: Decimal | None
    :param max_amount: Optional maximum amount filter
    :type max_amount: Decimal | None
    :param switch_trace_no: Optional switch trace number filter
    :type switch_trace_no: str | None
    :param reference_id: Optional reference ID filter
    :type reference_id: str | None
    :param reserve_number: Optional reserve number filter
    :type reserve_number: str | None
    :param time_min: Optional start date filter
    :type time_min: datetime | None
    :param time_max: Optional end date filter
    :type time_max: datetime | None
    :param bill_id: Optional bill ID filter
    :type bill_id: str | None
    :param pay_id: Optional pay ID filter
    :type pay_id: str | None
    :param bill_amount: Optional bill amount filter
    :type bill_amount: Decimal | None
    """
    offset: int
    length: int

    min_amount: Decimal | None = None
    max_amount: Decimal | None = None
    switch_trace_no: str | None = None
    reference_id: str | None = None
    reserve_number: str | None = None
    time_min: datetime | None = None
    time_max: datetime | None = None
    bill_id: str | None = None
    pay_id: str | None = None
    bill_amount: Decimal | None = None

    def to_payload(self) -> dict:
        """
        Convert to API payload dictionary.

        :return: Dictionary payload for API request
        :rtype: dict
        """
        payload = {
            "offset": self.offset,
            "length": self.length,
        }

        if self.min_amount is not None:
            payload["minAmount"] = self.min_amount
        if self.max_amount is not None:
            payload["maxAmount"] = self.max_amount
        if self.switch_trace_no:
            payload["switchTraceNo"] = self.switch_trace_no
        if self.reference_id:
            payload["referenceId"] = self.reference_id
        if self.reserve_number:
            payload["reserveNumber"] = self.reserve_number
        if self.time_min:
            payload["timeMin"] = self.time_min.isoformat()
        if self.time_max:
            payload["timeMax"] = self.time_max.isoformat()
        if self.bill_id:
            payload["billId"] = self.bill_id
        if self.pay_id:
            payload["payId"] = self.pay_id
        if self.bill_amount is not None:
            payload["billAmount"] = self.bill_amount

        return payload


class BillInquiryRequest(BaseModel):
    bill_id: str = field(metadata={"alias": "BillId"})
    pay_id: str = field(metadata={"alias": "PayId"})
    lang: str = field(default="fa", metadata={"alias": "Lang"})
