from __future__ import annotations


class DefenseModule:

    def evaluate(self, match) -> dict:

        return {
            "home_defense": None,
            "away_defense": None,
            "home_rating": 0.0,
            "away_rating": 0.0,
            "advantage": 0.0,
        }
