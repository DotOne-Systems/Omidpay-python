"""Custom exceptions used by the OmidPay SDK."""


class OmidPayException(Exception):
    """Base OmidPay exception."""

    def __init__(self, message: str, response_code: str | None = None) -> None:
        """Create an OmidPay exception with an optional response code.

        :param message: Human-readable error message.
        :param response_code: Optional API response code.
        """
        super().__init__(message)
        self.message = message
        self.response_code = response_code


class AuthenticationError(OmidPayException):
    """Authentication failed."""

    def __init__(self, message: str, response_code: str | None = None) -> None:
        """Create an authentication error.

        :param message: Human-readable error message.
        :param response_code: Optional API response code.
        """
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code


class ValidationError(OmidPayException):
    """Validation failed."""

    def __init__(self, message: str, response_code: str | None = None) -> None:
        """Create a validation error.

        :param message: Human-readable error message.
        :param response_code: Optional API response code.
        """
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code


class TransactionException(OmidPayException):
    """Transaction failure."""

    def __init__(self, message: str, response_code: str | None = None) -> None:
        """Create a transaction exception.

        :param message: Human-readable error message.
        :param response_code: Optional API response code.
        """
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code


class APIException(OmidPayException):
    """General API exception."""

    def __init__(self, message: str, response_code: str | None = None) -> None:
        """Create a general API exception.

        :param message: Human-readable error message.
        :param response_code: Optional API response code.
        """
        super().__init__(message, response_code)
        self.message = message
        self.response_code = response_code
