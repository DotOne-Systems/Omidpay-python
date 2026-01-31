"""Enum types used by the OmidPay SDK."""
from enum import Enum


class TransactionType(str, Enum):
    """Transaction type for payment requests."""

    GOODS = "EN_GOODS"
    BILL_PAY = "EN_BILL_PAY"
    CHARGE = "EN_CHARGE"
    VOCHER = "EN_VOCHER"
    TOP_UP = "EN_TOP_UP"
    PAY_THP = "PAY_THP_EN"


class ResponseCode(str, Enum):
    """Common OmidPay response codes per official documentation."""

    SUCCESS = "SUCCEED_ER"
    INVALID_CREDENTIALS = "INVALID_USERNAME_PASSWORD"
    INVALID_TOKEN = "INVALID_TOKEN"
    INVALID_AMOUNT = "INVALID_AMOUNT"
    TRANSACTION_NOT_FOUND = "TRANSACTION_NOT_FOUND"
    ALREADY_VERIFIED = "ALREADY_VERIFIED"
    ALREADY_REVERSED = "ALREADY_REVERSED"


class TransactionStatus(str, Enum):
    """High-level transaction states returned by the API."""

    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REVERSED = "REVERSED"
    FAILED = "FAILED"


class ApportionmentAccountType(str, Enum):
    """Account type used for apportionment settings."""

    MAIN = "enMain"
    OTHER = "enOther"
