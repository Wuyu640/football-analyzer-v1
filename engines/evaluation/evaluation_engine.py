from __future__ import annotations


class EvaluationEngine:

    def evaluate(
        self,
        prediction: dict,
        result: dict,
    ):

        return {
            "correct_score_hit": False,
            "over_hit": False,
            "prediction_error": 0.0,
            "brier_score": 0.0,
            "log_loss": 0.0,
        }
