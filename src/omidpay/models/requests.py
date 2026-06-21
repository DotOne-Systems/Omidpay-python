"""Request payload models for OmidPay endpoints."""

from decimal import Decimal
from dataclasses import dataclass

from .base import BaseModel
from .enums import TransactionType


@dataclass
class GenerateTokenWithNoSignRequest(BaseModel):
    """Request to generate a token without signing.

    :param trans_type: Transaction type.
    :param reserve_num: Merchant reserve number for the transaction.
    :param merchant_id: Merchant identifier assigned by OmidPay.
    :param amount: Transaction amount.
    :param redirect_url: Redirect URL after payment.
    :param terminal_id: Optional terminal identifier.
    :param product_id: Optional product identifier.
    :param goods_reference_id: Optional goods reference ID.
    :param merchant_goods_reference_id: Optional merchant goods reference ID.
    :param mobile_no: Optional customer mobile number.
    :param email: Optional customer email address.
    """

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
        """Convert the request to the API payload shape.

        :return: Dictionary payload expected by the OmidPay API.
        """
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
    """Request to verify a merchant transaction.

    :param token: Token obtained from a previous payment request.
    :param ref_num: Reference number returned by the payment gateway.
    """

    token: str
    ref_num: str

    def to_payload(self) -> dict[str, str]:
        """Convert the request to the API payload shape.

        :return: Dictionary payload expected by the OmidPay API.
        """
        return {
            "Token": self.token,
            "RefNum": self.ref_num,
        }


@dataclass
class LoginRequest(BaseModel):
    """Request to authenticate a merchant.

    :param username: Merchant username.
    :param password: Merchant password.
    """

    username: str
    password: str

    def to_payload(self) -> dict[str, str]:
        """Convert the request to the API payload shape.

        :return: Dictionary payload expected by the OmidPay API.
        """
        return {
            "UserName": self.username,
            "Password": self.password,
        }


@dataclass
class BillInquiryRequest(BaseModel):
    """Request to inquire a bill.

    :param bill_id: Unique bill identifier issued by the billing authority.
    :param pay_id: Payment identifier associated with the bill.
    :param lang: Response language code (e.g., ``"fa"``, ``"en"``).
    """

    bill_id: str
    pay_id: str
    lang: str | None = "fa"

    def to_payload(self) -> dict[str, str]:
        """Convert the request to the API payload shape.

        :return: Dictionary payload expected by the OmidPay API.
        """
        payload: dict[str, str] = {
            "BillId": self.bill_id,
            "PayId": self.pay_id,
        }
        if self.lang:
            payload["Lang"] = self.lang
        return payload


@dataclass
class GetCardInfoRequest(BaseModel):
    """Request to get stored card information for a given UserId.

    :param user_id: The user identifier whose cards should be returned.
    """

    user_id: str

    def to_payload(self) -> dict[str, str]:
        return {"UserId": self.user_id}



@dataclass
class SaveCardInfoRequest(BaseModel):
    """Request to save a card for a card holder.

    :param card_holder_id: Identifier for the card holder.
    :param card_pan: Card PAN (number).
    :param exp_date: Expiration date string.
    :param card_holder_name: Optional card holder name.
    """

    card_holder_id: str
    card_pan: str
    exp_date: str
    card_holder_name: str | None = None

    def to_payload(self) -> dict[str, str | None]:
        return {
            "CardHolderId": self.card_holder_id,
            "CardPan": self.card_pan,
            "ExpDate": self.exp_date,
            "CardHolderName": self.card_holder_name or "",
        }


@dataclass
class DeleteCardInfoRequest(BaseModel):
    """Request to delete a stored card.

    :param card_holder_id: Identifier for the card holder.
    :param card_pan: Card PAN to delete.
    """

    card_holder_id: str
    card_pan: str

    def to_payload(self) -> dict[str, str]:
        return {"CardHolderId": self.card_holder_id, "CardPan": self.card_pan}