from typing import Any, Dict
from dataclasses import dataclass, fields

@dataclass
class BaseModel:
    def to_dict(self) -> Dict[str, Any]:
        result = {}
        for f in fields(self):
            value = getattr(self, f.name)
            if value is None:
                continue
            key = f.metadata.get("alias", f.name)
            result[key] = value
        return result
