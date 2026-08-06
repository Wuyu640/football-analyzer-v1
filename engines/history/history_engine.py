from __future__ import annotations


class HistoryEngine:

    def analyze(
        self,
        home_team: int,
        away_team: int,
    ):

        return {
            "head_to_head": [],
            "home_wins": 0,
            "draws": 0,
            "away_wins": 0,
            "home_goals": 0,
            "away_goals": 0,
        }
