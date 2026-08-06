from __future__ import annotations


class TransfersEngine:

    def analyze(
        self,
        team_id: int,
    ):

        return {
            "team_id": team_id,
            "arrivals": [],
            "departures": [],
            "market_balance": 0.0,
            "impact_score": 0.0,
        }
