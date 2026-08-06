from __future__ import annotations


class BenchModule:

    def evaluate(self, match) -> dict:

        return {
            "home_bench": None,
            "away_bench": None,
            "home_rating": 0.0,
            "away_rating": 0.0,
            "advantage": 0.0,
        }
