"""Authentication resources for OmidPay sessions."""

from .base import BaseResource
from omidpay.models import LoginRequest, LoginResponse
from omidpay.exceptions import AuthenticationError, error_resolver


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
        resp = self._http.post("/Login/", json_data=payload)

        result = LoginResponse.from_dict(resp)
        if result.result != "erSucceed":
            message = error_resolver(result.result)
            raise AuthenticationError(message, response_code=result.result)

        self.config.session_id = result.session_id
        return result.session_id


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
        resp = await self._http.post("/Login/", json_data=payload)

        result = LoginResponse.from_dict(resp)
        if result.result != "erSucceed":
            message = error_resolver(result.result)
            raise AuthenticationError(message, response_code=result.result)

        self.config.session_id = result.session_id
        return result.session_id
