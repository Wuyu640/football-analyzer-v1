from __future__ import annotations


class ResultsModule:

    def evaluate(self, match) -> dict:

        return {
            "home_last_matches": [],
            "away_last_matches": [],
            "home_points": 0,
            "away_points": 0,
            "score": 0.0,
        }
