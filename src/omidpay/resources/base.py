"Base API resource class"

from omidpay.config import OmidPayConfig


class BaseResource:
    def __init__(self, config: OmidPayConfig) -> None:
        self.config = config

    def _build_context(self) -> dict:
        """
        Build WSContext for OmidPay API calls.
        Prefer SessionId if available, otherwise fallback to credentials.
        """
        if self.config.session_id:
            return {
                "WSContext": {
                    "SessionId": self.config.session_id
                }
            }

        return {
            "WSContext": {
                "UserName": self.config.username,
                "Password": self.config.password,
            }
        }

    
    def _wrap(self, payload: dict) -> dict:
        """
        Wrap request payload with WSContext.
        """
        return {
            **self._build_context(),
            **payload,
        }