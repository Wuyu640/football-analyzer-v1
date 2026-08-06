from __future__ import annotations

import json
from pathlib import Path


class StorageEngine:

    def __init__(self):

        self.folder = Path("data/history")

        self.folder.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save(
        self,
        match_id: str,
        prediction: dict,
    ):

        file = self.folder / f"{match_id}.json"

        file.write_text(
            json.dumps(
                prediction,
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
