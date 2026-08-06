from __future__ import annotations


class DataFormatter:

    def format(self, data: dict) -> dict:

        return {
            key.strip().lower(): value
            for key, value in data.items()
        }
