from __future__ import annotations


class ResultFormatter:

    def format(self, report: dict) -> dict:

        return {
            "match": report["match"],
            "confidence": report["confidence"],
            "predictions": report["top_scores"],
            "markets": report["over_goals"],
        }
