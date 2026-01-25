from dataclasses import field

from src.omidpay.models import BaseModel


class LoginRequest(BaseModel):
    username: str = field(metadata={"alias": "UserName"})
    password: str = field(metadata={"alias": "Password"})