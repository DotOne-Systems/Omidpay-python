"Base API resource class"

from omidpay.config import OmidPayConfig


class BaseResource:
    def __init__(self, config: OmidPayConfig) -> None:
        self.config = config

    def _build_context(self) -> dict:
        "WSContext for API requests"
        return {
            "WSContext": {
                "UserId": self.config.username,
                "Password": self.config.password,
            }
        }
