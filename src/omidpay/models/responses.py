"""Response payload models for OmidPay endpoints."""

from decimal import Decimal
from datetime import datetime
from dataclasses import dataclass


@dataclass
class BaseResponse:
    """Shared response fields for OmidPay API results."""

    result: str
    error_desc: str | None = None


@dataclass
class TokenResponseNoSign(BaseResponse):
    """Response for token generation requests.

    :param result: Result code returned by the API.
    :param error_desc: Optional error description from the API.
    :param token: Generated token string.
    :param expiration_date: Token expiration timestamp.
    """

    token: str | None = None
    expiration_date: datetime | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "TokenResponseNoSign":
        expiration_date = data.get("ExpirationDate")
        parsed_date = None
        if expiration_date:
            try:
                parsed_date = datetime.fromisoformat(
                    str(expiration_date).replace("Z", "+00:00")
                )
            except ValueError:
                parsed_date = None

        return cls(
            result=data.get("Result", ""),
            error_desc=data.get("ErrorDesc"),
            token=data.get("Token"),
            expiration_date=parsed_date,
        )


@dataclass
class VerifyMerchantTransResponse(BaseResponse):
    """Response for merchant transaction verification.

    :param result: Result code returned by the API.
    :param error_desc: Optional error description from the API.
    :param ref_num: Reference number returned by the gateway.
    :param amount: Verified transaction amount.
    """

    ref_num: str | None = None
    amount: Decimal | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "VerifyMerchantTransResponse":
        amount = data.get("Amount")
        parsed_amount = Decimal(amount) if amount else None

        return cls(
            result=data.get("Result", ""),
            error_desc=data.get("ErrorDesc"),
            ref_num=data.get("RefNum"),
            amount=parsed_amount,
        )


@dataclass
class LoginResponse(BaseResponse):
    """Response for authentication requests.

    :param result: Result code returned by the API.
    :param error_desc: Optional error description from the API.
    :param session_id: Session ID returned after authentication.
    """

    session_id: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "LoginResponse":
        return cls(
            result=data.get("Result", ""),
            error_desc=data.get("ErrorDesc"),
            session_id=data.get("SessionId"),
        )


@dataclass
class BillInquiryResponse(BaseResponse):
    """Response for bill inquiry requests.

    :param result: Result code returned by the API.
    :param error_desc: Optional error description from the API.
    :param bill_id: Bill identifier returned by the API.
    :param pay_id: Payment identifier returned by the API.
    :param amount: Amount for the bill inquiry.
    :param service_desc: Service description, if provided.
    :param logo_service: Service logo identifier, if provided.
    :param code_response: Provider response code, if provided.
    """

    bill_id: str | None = None
    pay_id: str | None = None
    amount: int | None = None
    service_desc: str | None = None
    logo_service: str | None = None
    code_response: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "BillInquiryResponse":
        return cls(
            result=data.get("Result", ""),
            error_desc=data.get("ErrorDesc"),
            bill_id=data.get("BillId"),
            pay_id=data.get("PayId"),
            amount=data.get("Amount"),
            service_desc=data.get("ServiceDesc"),
            logo_service=data.get("LogoService"),
            code_response=data.get("CodeRespon"),
        )


@dataclass
class CardInfo:
    """Single stored card information."""

    card_holder_id: str | None = None
    card_number: str | None = None
    exp_date: str | None = None
    card_holder_name: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "CardInfo":
        # Accept both camelCase and lowercase keys depending on API.
        return cls(
            card_holder_id=data.get("cardHolderId") or data.get("CardHolderId") or data.get("cardholderid"),
            card_number=data.get("cardNumber") or data.get("CardNumber") or data.get("cardpan"),
            exp_date=data.get("expDate") or data.get("ExpDate"),
            card_holder_name=data.get("cardHolderName") or data.get("CardHolderName"),
        )


@dataclass
class GetCardInfoResponse(BaseResponse):
    """Response for getCardInfo endpoint containing a list of cards."""

    card_info: list[CardInfo] | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "GetCardInfoResponse":
        # Some APIs return 'Result' while others use 'result'. Normalize.
        result_code = data.get("Result") or data.get("result") or ""
        error_desc = data.get("ErrorDesc") or data.get("errorDesc")
        raw_cards = data.get("CardInfo") or data.get("cardInfo") or []
        cards = [CardInfo.from_dict(c) for c in raw_cards] if isinstance(raw_cards, list) else []
        return cls(result=result_code, error_desc=error_desc, card_info=cards)

        
class SaveDeleteCardResponse(BaseResponse):
    """Response for saveCardInfo and deleteCardInfo endpoints.

    :param result: Result code returned by the API.
    :param error_desc: Optional error description.
    :param result_code: Numeric result code from API (if provided).
    """

    result_code: int | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "SaveDeleteCardResponse":
        result_code_val = data.get("ResultCode") or data.get("resultCode")
        # convert to int when possible
        parsed = None
        if result_code_val is not None:
            try:
                parsed = int(result_code_val)
            except (ValueError, TypeError):
                parsed = None
        return cls(result=data.get("Result", ""), error_desc=data.get("ErrorDesc"), result_code=parsed)
    
