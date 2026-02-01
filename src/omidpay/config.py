"""Configuration objects used by the OmidPay clients."""

from dataclasses import dataclass


@dataclass
class OmidPayConfig:
    """Configuration for OmidPay API clients.

    Stores merchant credentials and client runtime options.

    :param username: Merchant username.
    :param password: Merchant password.
    :param merchant_id: Merchant identifier assigned by OmidPay.
    :param terminal_id: Optional terminal identifier.
    :param session_id: Optional session ID returned after authentication.
    :param base_url: Base URL for OmidPay REST services.
    :param timeout: Request timeout in seconds.
    :param verify_ssl: Whether to verify SSL certificates for HTTPS requests.
    """

    username: str
    password: str
    merchant_id: str
    terminal_id: str | None = None

    session_id: str | None = None
    
    base_url: str = "https://ref.omidpayment.ir/ref-payment/RestServices/mts"
    timeout: int = 30
    verify_ssl: bool = True
