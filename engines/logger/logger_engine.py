from __future__ import annotations

from datetime import datetime
from pathlib import Path


class LoggerEngine:

    def __init__(self):

        self.folder = Path("logs")

        self.folder.mkdir(
            parents=True,
            exist_ok=True,
        )

    def log(
        self,
        message: str,
    ):

        file = self.folder / "vargpt.log"

        with file.open(
            "a",
            encoding="utf-8",
        ) as f:

            f.write(
                f"[{datetime.now().isoformat()}] {message}\n"
            )
