from __future__ import annotations

from engines.risk.risk_engine import RiskEngine


class FinalPredictionEngine:

    def __init__(self):

        self.risk = RiskEngine()

    def predict(
        self,
        prediction: dict,
        consensus: dict,
    ):

        risk = self.risk.evaluate(
            prediction,
            consensus,
        )

        return {
            "correct_scores": prediction.get("correct_scores", []),
            "overs": prediction.get("overs", []),
            "risk": risk,
            "final_confidence": consensus.get("confidence", 0.0),
        }
