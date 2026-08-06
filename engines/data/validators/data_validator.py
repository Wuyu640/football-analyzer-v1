from __future__ import annotations


class DataValidator:

    REQUIRED_FIELDS = (
        "league",
        "season",
        "home_team",
        "away_team",
        "match_date",
    )

    def validate(self, data: dict) -> bool:

        for field in self.REQUIRED_FIELDS:

            if field not in data:
                return False

            if data[field] in ("", None):
                return False

        return True
