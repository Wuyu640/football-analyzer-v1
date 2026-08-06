from __future__ import annotations


class MarketEngine:

    def analyze(
        self,
        predictions: dict,
        odds: dict,
    ):

        return {
            "best_correct_scores": [],
            "best_overs": [],
            "market_confidence": 0.0,
            "value_score": 0.0,
        }
