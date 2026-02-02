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


ERROR_MESSAGES: dict[str, str] = {
          "500": "خطایی در اتصال به بانک رخ داده است.",
          "1001": "تراکنش ناموفق بود زیرا مبلغ پرداختی خریدار با مبلغ مورد نظر مغایرت دارد.",
          "1002": "تراکنش ناموفق بود زیرا مبلغ پرداختی نامتعارف بود.",
          "1003": "تراکنش ناموفق بود.",
          "TRANSACTION_NOT_FOUND_ERROR": "تراکنش اصلی پیدا نشد یا شماره پیگیری ارسال شده اشتباه است.",
          "TRANSACTION_IS_NOT_VERIFIABLE": "تراکنش قبل از تایید شدن توسط سیستم برگشت خورده است.",
          "INVALID_SESSION_EXCEPTION": "جلسه کاری کاربر در سمت سرور منقضی شده است و فروشنده باید دوباره درخواست خود را تکرار کند.",
          "SYSTEM_ERROR": "خطای داخلی بانک رخ داده است. با پشتیبانی بانک تماس بگیرید.",
          "WsValidationException": "مقادیر ورودی نامعتبر هستند.",
          "WsInvalidCredentialException": "نام کاربری یا کلمه عبور درگاه فروشنده اشتباه است.",
          "WsClientAddressException": "درگاه از طرف بانک برای این سایت فعال نیست و یا آی پی اشتباه است.",
          "WsBlockUserException": "به علت ناموفق بودن تلاش های متوالی برای ورود به سیستم پرداخت ، فعلا امکان برقراری ارتباط با بانک امکان پذیر نمی باشد.",
          "WsInvalidSessionException": "SESSION_ID ارسال شده منقضی شده است.",
          "WsDuplicateTransactionException": "درخواست تسویه حساب قبلا ثبت شده است یا زمان درخواست تسویه به اتمام رسیده است.",
          "WsTransactionNotFoundException": "شماره فروشنده نامعتبر است.",
          "WsInvalidTokenException": "Token خرید نامعتبر است یا برای این فروش نیست.",
          "WsPaymentVerificationException": "امکان تایید وجود ندارد.",
          "WsInvalidAmountException": "مبلغ تایید با مبلغ تراکنش یکسان نیست.",
          "erScm_DBException": "خطای ناشناخته بانک اطلاعاتی",
          "erScm_TransactionCompletebefore": "تراکنش قبلا تعیین تكلیف شده است",
          "erScm_AcceptorHaveManyTerminal": "پذیرنده دارای چندین ترمینال اینترنتی می باشد",
          "erScm_InvalidAcceptorType": "پذیرنده از نوع اینترنتی نمی باشد",
          "erScm_InquryNotApprove": "جواب استعلام موفقیت آمیز نبود",
          "erScm_InvalidPorductId": "فرمت کد محصول معتبر نمی باشد",
          "erScm_InvalidRequestParam": "داده های درخواستی معتبر نمی باشد",
          "erScm_InvalidMobileNo": "فرمت کد موبایل معتبر نمی باشد",
          "erScm_BillPaymentIsRepeated": "پرداخت قبض تكراری می باشد",
          "erScm_ReverseNotAllowed": "ریوس تراکنش مجاز نمی باشد",
          "erScm_TransactionNotPermitted": "تراکنش معتبر نمی باشد",
          "erScm_InvalidParamLength": "طول پارامتر معتبرنمی باشد",
          "erScm_InvalidGoodsReferenceIdLen": "فرمت شناسه خرید معتبر نمی باشد",
          "erScm_IncalidMerchantGoodsReferenceIdLen": "فرمت شناسه خرید پذیرنده معتبر نمی باشد",
          "erScm_InvalidEmailAddLen": "فرمت ایمیل معتبر نمی باشد",
          "erScm_InvalidSourceIP": "آی پی مجاز نمی باشد",
          "erScm_InvalidBillList": "لیست قبوض خالی هست",
          "erScm_RepeatedBillId": "شناسه قبض تكراری می باشد",
          "erScm_AcceptorWebInfoNotDefined": "پارامترهای اینترنتی پذیرنده تعریف نشده است",
          "erScm_Repeat": "تكرار باید انجام گیرد",
          "erScm_InvalidChannelId": "کد کانال معتبر نمی باشد",
          "erScm_InvalidUserId": "کد کاربر معتبر نمی باشد",
          "erScm_InvalidAcceptorStatus": "پذیرنده فعال نمی باشد",
          "erScm_InvalidTerminalStatus": "ترمینال فعال نمی باشد",
          "erScm_UseridOrPassIsRequired": "کد کاربر و رمز اجباریست",
          "erScm_InvalidUserType": "نوع کاربر معتبر نمی باشد",
          "erScm_UserExpired": "کاربر منقضی شده است",
          "erScm_UserNotActive": "کاربر غیر فعال هست",
          "erScm_UserTemporaryInActive": "کاربر موقتا غیر فعال هست",
          "erScm_UserSessionGenerateError": "خطا در صدور مجوز لاگین",
          "erScm_UserPassMinLengthError": "خطا در حداقل طول رمز",
          "erScm_UserPassMaxLengthError": "خطا در حداکثر طول رمز",
          "erScm_InvalidPasswordChars": "کاراکتر های نامجاز در رمز",
          "erScm_InvalidSession": "مجوز لاگین معتبر نمی باشد",
          "erScm_NotAllowedToService": "کاربر مجوز انجام سرویس را ندارد",
          "erScm_SessionIsExpired": "مجوز لاگین منقضی شده است",
          "erScm_InvalidData": "دیتا معتبر نمی باشد",
          "erScm_InvalidUser": "کاربر معتبر نمی باشد",
          "erScm_InvalidUserCertificatePass": "خطای رمز سرتیفكیت",
          "erScm_InvalidUserSourceIp": "آی پی مجاز نمی باشد",
          "erScm_AASError": "خطای سرور",
          "erScm_SCMError": "خطای سرور",
          "erScm_UnknownError": "خطای ناشناخته",
          "erScm_MerchantNotHaveOrManySomeProduct": "پذیرنده یا دارای این محصول نمی باشد یا چند محصول مشابه دارد",
          "erScm_VerifyUserNotEqualWithTransUser": "کد کاربر تایید کننده با کد کاربر درخواست کننده تراکنش متفاوت هست",
          "erScm_TransAmountNotEqualWithSrvcAmnt": "مبلغ تراکنش با مبلغ سرویس فروش وچر متفاوت هست"
      }


def error_resolver(error: str | None, error_desc: str | None = None) -> str | None:
    if not error:
        return error_desc
    if error in ERROR_MESSAGES:
        return ERROR_MESSAGES[error]
    if error_desc:
        return error_desc
    return f"خطای با شناسه {error} داده است."
    
