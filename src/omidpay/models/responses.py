from dataclasses import dataclass

@dataclass
class LoginResponse:
    result: str
    session_id: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "LoginResponse":
        return cls(
            result=data.get("Result"),
            session_id=data.get("SessionId"),
        )
