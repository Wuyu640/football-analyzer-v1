from __future__ import annotations


class CompetitionModule:

    def evaluate(self, match: dict) -> dict:

        return {
            "competition": match["league"],
            "importance": 0.0,
            "score": 0.0,
        }
