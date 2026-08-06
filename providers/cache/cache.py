from __future__ import annotations

import json
from pathlib import Path
from hashlib import sha256


class ProviderCache:

    def __init__(self, directory: str = "data/provider_cache"):

        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:

        filename = sha256(key.encode()).hexdigest() + ".json"

        return self.directory / filename

    def get(self, key: str):

        path = self._path(key)

        if not path.exists():
            return None

        return json.loads(path.read_text(encoding="utf-8"))

    def set(self, key: str, value):

        path = self._path(key)

        path.write_text(
            json.dumps(value, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
