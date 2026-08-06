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
        predictions,
        probabilities,
    ):

        confidence = 0.50

        if offensive["home_xg"] + offensive["away_xg"] > 2.5:
            confidence += 0.05

        if len(predictions["scores"]) >= 10:
            confidence += 0.05

        confidence = min(confidence, 0.99)

        if confidence >= 0.85:
            level = "VERY HIGH"
        elif confidence >= 0.70:
            level = "HIGH"
        elif confidence >= 0.55:
            level = "MEDIUM"
        else:
            level = "LOW"

        return {
            "confidence": round(confidence, 3),
            "level": level,
        }
