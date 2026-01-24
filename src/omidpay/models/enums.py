from enum import Enum


class TransactionType(str, Enum):
    "Transaction type for payment requests"

    GOODS = "EN_GOODS"
    BILL = "EN_BILL"
    CHARGE = "EN_CHARGE"


class ResponseCode(str, Enum):
    "Common OmidPay response codes per official documentation"

    SUCCESS = "SUCCEED_ER"
    INVALID_CREDENTIALS = "INVALID_USERNAME_PASSWORD"
    INVALID_TOKEN = "INVALID_TOKEN"
    INVALID_AMOUNT = "INVALID_AMOUNT"
    TRANSACTION_NOT_FOUND = "TRANSACTION_NOT_FOUND"
    ALREADY_VERIFIED = "ALREADY_VERIFIED"
    ALREADY_REVERSED = "ALREADY_REVERSED"


class TransactionStatus(str, Enum):
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REVERSED = "REVERSED"
    FAILED = "FAILED"
