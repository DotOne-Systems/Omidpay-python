"""Authentication resources for OmidPay sessions."""

from .base import BaseResource
from omidpay.models import LoginRequest, LoginResponse
from omidpay.exceptions import (
    AuthenticationError,
    OmidPayException,
    error_resolver,
)
from omidpay.models.enums import ResponseCode


class Auth(BaseResource):
    """Synchronous authentication resource."""

    def __init__(self, http, config):
        """Create the auth resource with an HTTP client and config.

        :param http: Synchronous HTTP client instance.
        :param config: Client configuration with credentials and options.
        """
        super().__init__(config)
        self._http = http

    def login(self) -> str:
        """Authenticate and store the SessionId in configuration.

        :return: Session ID returned by the API.
        :raises AuthenticationError: When authentication fails.
        """
        req = LoginRequest(
            username=self.config.username,
            password=self.config.password,
        )

        payload = self._wrap(req.to_payload())
        resp = self._http.post("/merchantLogin/", json_data=payload)

        result = LoginResponse.from_dict(resp)
        if result.result != "erSucceed":
            message = error_resolver(result.result)
            raise AuthenticationError(message, response_code=result.result)

        self.config.session_id = result.session_id
        return result.session_id

    def logout(self) -> bool:
        """Log out the current session.

        This will POST the session id directly to the `/merchantLogout/`
        endpoint. If there is no active session on the client configuration
        an `OmidPayException` is raised.

        :return: True when logout succeeded.
        :raises OmidPayException: On API failure or parse errors.
        """
        if not self.config.session_id:
            raise OmidPayException("No active session to log out.")

        payload = {"SessionId": self.config.session_id}
        resp = self._http.post("/merchantLogout/", json_data=payload)

        try:
            result_code = resp.get("Result") or resp.get("result")
            numeric = resp.get("ResultCode") if "ResultCode" in resp else resp.get("resultCode")
        except Exception as exc:
            raise OmidPayException("Failed to parse logout response") from exc

        if result_code != ResponseCode.SUCCESS.value or int(numeric or 0) != 1:
            message = error_resolver(result_code) or resp.get("ErrorDesc") or resp.get("errorDesc")
            raise OmidPayException(message or "Logout failed", response_code=result_code)

        self.config.session_id = None
        return True


class AsyncAuth(BaseResource):
    """Asynchronous authentication resource."""

    def __init__(self, http, config):
        """Create the async auth resource with an HTTP client and config.

        :param http: Async HTTP client instance.
        :param config: Client configuration with credentials and options.
        """
        super().__init__(config)
        self._http = http

    async def login(self) -> str:
        """Authenticate asynchronously and store the SessionId in configuration.

        :return: Session ID returned by the API.
        :raises AuthenticationError: When authentication fails.
        """
        req = LoginRequest(
            username=self.config.username,
            password=self.config.password,
        )

        payload = self._wrap(req.to_payload())
        resp = await self._http.post("/merchantLogin/", json_data=payload)

        result = LoginResponse.from_dict(resp)
        if result.result != "erSucceed":
            message = error_resolver(result.result)
            raise AuthenticationError(message, response_code=result.result)

        self.config.session_id = result.session_id
        return result.session_id

    async def logout(self) -> bool:
        """Asynchronously log out the current session.

        :return: True when logout succeeded.
        :raises OmidPayException: On API failure or parse errors.
        """
        if not self.config.session_id:
            raise OmidPayException("No active session to log out.")

        payload = {"SessionId": self.config.session_id}
        resp = await self._http.post("/merchantLogout/", json_data=payload)

        try:
            result_code = resp.get("Result") or resp.get("result")
            numeric = resp.get("ResultCode") if "ResultCode" in resp else resp.get("resultCode")
        except Exception as exc:
            raise OmidPayException("Failed to parse logout response") from exc

        if result_code != ResponseCode.SUCCESS.value or int(numeric or 0) != 1:
            message = error_resolver(result_code) or resp.get("ErrorDesc") or resp.get("errorDesc")
            raise OmidPayException(message or "Logout failed", response_code=result_code)

        self.config.session_id = None
        return True
