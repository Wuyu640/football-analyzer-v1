from __future__ import annotations


class ValueEngine:

    def analyze(
        self,
        predictions: dict,
        market: dict,
    ):

        return {
            "value_bets": [],
            "expected_value": 0.0,
            "risk": 0.0,
            "recommended": [],
        }
