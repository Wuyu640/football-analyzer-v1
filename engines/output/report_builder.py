from __future__ import annotations


class ReportBuilder:

    def build(
        self,
        analysis: dict,
    ) -> dict:

        return {
            "match": analysis["match"],
            "confidence": analysis["confidence"],
            "top_scores": [
                {
                    "score": s.score,
                    "probability": round(s.probability, 4),
                }
                for s in analysis["prediction"]["scores"][:10]
            ],
            "over_goals": {
                "over_1_5": round(analysis["prediction"]["goals"].over_15, 4),
                "over_2_5": round(analysis["prediction"]["goals"].over_25, 4),
                "over_3_5": round(analysis["prediction"]["goals"].over_35, 4),
            },
        }
