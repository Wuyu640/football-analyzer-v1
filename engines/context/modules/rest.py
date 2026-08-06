from __future__ import annotations


class RestModule:

    def evaluate(self, match) -> dict:

        return {
            "home_rest_days": 0,
            "away_rest_days": 0,
            "fatigue_score": 0.0,
            "score": 0.0,
        }
