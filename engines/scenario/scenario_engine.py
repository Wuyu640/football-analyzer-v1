from __future__ import annotations


class ScenarioEngine:

    def generate(
        self,
        expected_score: dict,
    ):

        return {
            "low_scoring": 0.0,
            "balanced": 0.0,
            "high_scoring": 0.0,
            "home_dominates": 0.0,
            "away_dominates": 0.0,
        }
