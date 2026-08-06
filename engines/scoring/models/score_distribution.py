from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RankedScore:

    score: str
    probability: float


class ScoreDistribution:

    def rank(self, probabilities):

        ranked = sorted(
            probabilities,
            key=lambda x: x.probability,
            reverse=True,
        )

        return [
            RankedScore(
                score=f"{x.home_goals}-{x.away_goals}",
                probability=x.probability,
            )
            for x in ranked
        ]
