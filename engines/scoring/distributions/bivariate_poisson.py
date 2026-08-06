from __future__ import annotations

from dataclasses import dataclass

from engines.scoring.distributions.poisson import Poisson


@dataclass(slots=True)
class ScoreProbability:
    home_goals: int
    away_goals: int
    probability: float


class BivariatePoisson:

    def __init__(self):
        self.poisson = Poisson()

    def generate(
        self,
        home_xg: float,
        away_xg: float,
        max_goals: int = 8,
    ) -> list[ScoreProbability]:

        scores: list[ScoreProbability] = []

        for home in range(max_goals + 1):

            ph = self.poisson.probability(home_xg, home)

            for away in range(max_goals + 1):

                pa = self.poisson.probability(away_xg, away)

                scores.append(
                    ScoreProbability(
                        home_goals=home,
                        away_goals=away,
                        probability=ph * pa,
                    )
                )

        scores.sort(
            key=lambda x: x.probability,
            reverse=True,
        )

        total = sum(x.probability for x in scores)

        if total > 0:

            for s in scores:
                s.probability /= total

        return scores
