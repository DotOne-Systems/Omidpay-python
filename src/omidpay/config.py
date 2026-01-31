from dataclasses import dataclass


@dataclass
class OmidPayConfig:
    "Configuration for OmidPay API client"

    username: str
    password: str
    merchant_id: str
    terminal_id: str | None = None

    session_id: str | None = None
    
    base_url: str = "https://ref.omidpayment.ir/ref-payment/RestServices/mts"
    timeout: int = 30
    verify_ssl: bool = True
