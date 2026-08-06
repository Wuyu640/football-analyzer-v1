from __future__ import annotations


class NewsEngine:

    def analyze(
        self,
        home_team: str,
        away_team: str,
    ):

        return {
            "home_news": [],
            "away_news": [],
            "impact_score": 0.0,
        }
