from omidpay.models.requests import LoginRequest
from omidpay.models.responses import LoginResponse
from omidpay.exceptions import AuthenticationError
from omidpay.resources.base import BaseResource


class AuthResource(BaseResource):
    def __init__(self, http, config):
        super().__init__(config)
        self._http = http

    def login(self) -> str:
        """
        Authenticate and store SessionId in config.
        """
        req = LoginRequest(
            username=self.config.username,
            password=self.config.password,
        )

        payload = self._wrap(req.to_dict())
        resp = self._http.post("/Login", json=payload)

        result = LoginResponse.from_dict(resp)
        if result.result != "ER_SUCCEED":
            raise AuthenticationError(result.result)

        self.config.session_id = result.session_id
        return result.session_id

