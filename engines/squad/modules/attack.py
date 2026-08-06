from __future__ import annotations


class AttackModule:

    def evaluate(self, match) -> dict:

        return {
            "home_attack": None,
            "away_attack": None,
            "home_rating": 0.0,
            "away_rating": 0.0,
            "advantage": 0.0,
        }
