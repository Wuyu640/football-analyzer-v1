from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
import json
from typing import Any


class JsonDatabase:
    def __init__(self, path: str = "data/store.json") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("{}", encoding="utf-8")

    def read(self) -> dict[str, Any]:
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}

    def write(self, data: dict[str, Any]) -> None:
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def save_item(self, key: str, value: Any) -> None:
        data = self.read()
        if hasattr(value, "__dataclass_fields__"):
            data[key] = asdict(value)
        else:
            data[key] = value
        self.write(data)
