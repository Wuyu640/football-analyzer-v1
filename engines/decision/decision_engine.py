from __future__ import annotations

from engines.explain.explain_engine import ExplainEngine


class DecisionEngine:

    def __init__(self):

        self.explainer = ExplainEngine()

    def decide(
        self,
        prediction: dict,
        scenarios: dict,
    ):

        report = self.explainer.generate(
            prediction,
            scenarios,
        )

        return {
            "recommended_correct_scores": [],
            "recommended_overs": [],
            "confidence": 0.0,
            "report": report,
        }
