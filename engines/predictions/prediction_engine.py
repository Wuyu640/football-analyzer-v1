from __future__ import annotations


class PredictionEngine:

    def predict(
        self,
        probability_model,
    ) -> dict:

        return {
            "correct_scores": [],
            "over_15": 0.0,
            "over_25": 0.0,
            "over_35": 0.0,
        }
