from __future__ import annotations


class PossessionModule:

    def evaluate(self, match) -> dict:

        return {
            "home_possession_style": None,
            "away_possession_style": None,
            "home_control": 0.0,
            "away_control": 0.0,
            "score": 0.0,
        }
