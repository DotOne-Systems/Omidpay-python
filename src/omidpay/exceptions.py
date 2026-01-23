class OmidPayException(Exception):
    "Base OmidPay exception"

    def __init__(self, message: str, response_code: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.response_code = response_code

class TransactionException(OmidPayException):
    "Transaction failure"

