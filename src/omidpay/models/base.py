"""Base model helpers for OmidPay dataclasses."""

from __future__ import annotations

from dataclasses import asdict, is_dataclass
from typing import Any


class BaseModel:
    """Common helpers shared by request models."""

    def to_dict(self) -> dict[str, Any]:
        """Return a dictionary representation of the model.

        :return: Dictionary representation of the dataclass fields.
        """
        if is_dataclass(self):
            return asdict(self)
        return dict(self.__dict__)
