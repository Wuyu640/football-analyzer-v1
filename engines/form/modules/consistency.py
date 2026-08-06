from __future__ import annotations


class ConsistencyModule:

    def evaluate(self, match) -> dict:

        return {
            "home_consistency": 0.0,
            "away_consistency": 0.0,
            "home_trend": None,
            "away_trend": None,
            "score": 0.0,
        }
