from __future__ import annotations


class StyleMatchupModule:

    def evaluate(
        self,
        context,
        squad,
        form,
        style,
    ) -> dict:

        return {
            "home_advantage": 0.0,
            "away_advantage": 0.0,
            "expected_dominance": None,
            "critical_zones": [],
            "score": 0.0,
        }
