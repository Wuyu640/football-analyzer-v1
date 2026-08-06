from __future__ import annotations


class ScheduleEngine:

    def analyze(
        self,
        home_team: int,
        away_team: int,
    ):

        return {
            "home_rest_days": 0,
            "away_rest_days": 0,
            "home_matches_last_30_days": 0,
            "away_matches_last_30_days": 0,
            "fatigue_score": 0.0,
        }
