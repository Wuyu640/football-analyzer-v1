from __future__ import annotations


class GoalkeeperModule:

    def evaluate(self, match) -> dict:

        return {
            "home_goalkeeper": None,
            "away_goalkeeper": None,
            "home_rating": 0.0,
            "away_rating": 0.0,
            "advantage": 0.0,
        }
