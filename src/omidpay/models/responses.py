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
