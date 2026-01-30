from __future__ import annotations

from dataclasses import asdict, is_dataclass
from typing import Any


class BaseModel:
    def to_dict(self) -> dict[str, Any]:
        if is_dataclass(self):
            return asdict(self)
        return dict(self.__dict__)
