from decimal import Decimal
from dataclasses import dataclass

from .base import BaseModel
from .enums import TransactionType


@dataclass
class GenerateTokenWithNoSignRequest(BaseModel):
    "Request to generate a token without signing"

    trans_type: TransactionType
    reserve_num: str
    merchant_id: str
    amount: Decimal
    redirect_url: str
    terminal_id: str | None = None
    product_id: str | None = None
    goods_reference_id: str | None = None
    merchant_goods_reference_id: str | None = None
    mobile_no: str | None = None
    email: str | None = None

    def to_payload(self) -> dict[str, str]:
        return {
            "TransType": self.trans_type.value,
            "ReserveNum": self.reserve_num,
            "MerchantId": self.merchant_id,
            "Amount": str(int(self.amount)),
            "RedirectUrl": self.redirect_url,
            "TerminalId": self.terminal_id or "",
            "ProductId": self.product_id or "",
            "GoodsReferenceID": self.goods_reference_id or "",
            "MerchatGoodReferenceID": self.merchant_goods_reference_id or "",
            "MobileNo": self.mobile_no or "",
            "Email": self.email or "",
        }


@dataclass
class VerifyMerchantTransRequest(BaseModel):
    "Request to verify a merchant transaction"

    token: str
    ref_num: str

    def to_payload(self) -> dict[str, str]:
        return {
            "Token": self.token,
            "RefNum": self.ref_num,
        }


@dataclass
class LoginRequest(BaseModel):
    "Request to authenticate a merchant"

    username: str
    password: str

    def to_payload(self) -> dict[str, str]:
        return {
            "UserName": self.username,
            "Password": self.password,
        }


@dataclass
class BillInquiryRequest(BaseModel):
    "Request to inquire a bill"

    bill_id: str
    pay_id: str
    lang: str = "fa"

    def to_payload(self) -> dict[str, str]:
        return {
            "BillId": self.bill_id,
            "PayId": self.pay_id,
            "Lang": self.lang,
        }
