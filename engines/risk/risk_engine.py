from __future__ import annotations


class RiskEngine:

    def evaluate(
        self,
        prediction: dict,
        consensus: dict,
    ):

        return {
            "risk_level": "MEDIUM",
            "volatility": 0.0,
            "recommended_stake": 0.0,
            "bankroll_percentage": 0.0,
        }
