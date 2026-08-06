from __future__ import annotations


class ConfidenceEngine:

    def evaluate(
        self,
        context,
        squad,
        form,
        style,
        matchup,
        offensive,
        probabilities,
        predictions,
    ) -> dict:

        return {
            "confidence": 0.0,
            "level": "",
            "reasons": [],
        }
