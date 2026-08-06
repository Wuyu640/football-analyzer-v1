from __future__ import annotations

import json
from pathlib import Path


class CacheEngine:

    def __init__(self, folder: str = "data/cache") -> None:
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)

    def load(self, name: str) -> dict:

        file = self.folder / f"{name}.json"

        if not file.exists():
            return {}

        return json.loads(file.read_text(encoding="utf-8"))

    def save(self, name: str, data: dict) -> None:

        file = self.folder / f"{name}.json"

        file.write_text(
            json.dumps(data, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
