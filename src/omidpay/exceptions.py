class OmidPayException(Exception):
    "Base OmidPay exception"

    def __init__(self, message: str, response_code: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.response_code = response_code


class AuthenticationError(OmidPayException):
    "Authentication failed"
    def __init__(self, message: str, response_code: str | None = None) -> None:
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code


class ValidationError(OmidPayException):
    "Validation failed"
    def __init__(self, message: str, response_code: str | None = None) -> None:
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code


class TransactionException(OmidPayException):
    "Transaction failure"
    def __init__(self, message: str, response_code: str | None = None) -> None:
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code

class APIException(OmidPayException):
    "General API exception"
    def __init__(self, message: str, response_code: str | None = None) -> None:
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code