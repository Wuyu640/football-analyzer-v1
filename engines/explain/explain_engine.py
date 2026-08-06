from __future__ import annotations

from engines.reasoning.reasoning_engine import ReasoningEngine


class ExplainEngine:

    def __init__(self):

        self.reasoning = ReasoningEngine()

    def generate(
        self,
        prediction: dict,
        scenarios: dict,
    ):

        explanation = self.reasoning.explain(
            prediction,
            scenarios,
        )

        return {
            "prediction": prediction,
            "scenarios": scenarios,
            "explanation": explanation,
        }
