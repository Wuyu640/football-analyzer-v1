from __future__ import annotations


class ReasoningEngine:

    def explain(
        self,
        prediction: dict,
        scenarios: dict,
    ):

        return {
            "summary": "",
            "positive_factors": [],
            "negative_factors": [],
            "key_reason": "",
            "confidence_reason": "",
        }
