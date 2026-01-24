from dataclasses import field
from .base import BaseModel


class LoginRequest(BaseModel):
    username: str = field(metadata={"alias": "UserName"})
    password: str = field(metadata={"alias": "Password"})