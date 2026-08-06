from __future__ import annotations

from engines.evaluation.evaluation_engine import EvaluationEngine


class TrainingEngine:

    def __init__(self):

        self.evaluator = EvaluationEngine()

    def train(
        self,
        prediction: dict,
        result: dict,
    ):

        evaluation = self.evaluator.evaluate(
            prediction,
            result,
        )

        return {
            "evaluation": evaluation,
            "weights_updated": False,
            "learning_rate": 0.01,
        }
