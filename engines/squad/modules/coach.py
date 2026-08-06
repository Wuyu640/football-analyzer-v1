from __future__ import annotations


class CoachModule:

    def evaluate(self, match) -> dict:

        return {
            "home_coach": None,
            "away_coach": None,
            "home_rating": 0.0,
            "away_rating": 0.0,
            "advantage": 0.0,
        }
