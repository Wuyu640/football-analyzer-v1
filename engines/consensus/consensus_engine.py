from __future__ import annotations


class ConsensusEngine:

    def combine(
        self,
        prediction: dict,
        history: dict,
        market: dict,
    ):

        return {
            "correct_scores": [],
            "overs": [],
            "confidence": 0.0,
            "agreement": 0.0,
        }
