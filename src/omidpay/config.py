from dataclasses import dataclass


@dataclass
class OmidPayConfig:
    "Configuration for OmidPay API client"

    username: str
    password: str
    terminal_id: str | None = None

    session_id: str | None = None
    
    base_url: str = "http://ref.omidpayment.ir/ref-payment/RestServices/mts"
    timeout: int = 30
