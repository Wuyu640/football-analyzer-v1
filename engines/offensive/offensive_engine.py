from __future__ import annotations


class OffensiveEngine:

    def analyze(
        self,
        context,
        squad,
        form,
        style,
        matchup,
    ) -> dict:

        return {
            "home_xg": 0.0,
            "away_xg": 0.0,
            "home_shots": 0,
            "away_shots": 0,
            "home_shots_on_target": 0,
            "away_shots_on_target": 0,
            "home_corners": 0,
            "away_corners": 0,
        }
