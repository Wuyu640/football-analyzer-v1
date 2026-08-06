from __future__ import annotations

from core.types import ScoreProbability
from engines.math.poisson_engine import PoissonEngine


class ScoreEngine:
    def __init__(self) -> None:
        self.poisson = PoissonEngine()

    def top_scores(self, xg_home: float, xg_away: float, limit: int = 10) -> list[ScoreProbability]:
        candidates: list[ScoreProbability] = []
        for home_goals in range(0, 6):
            for away_goals in range(0, 6):
                prob = self.poisson.probability(xg_home, xg_away, home_goals, away_goals)
                candidates.append(ScoreProbability(score=f"{home_goals}-{away_goals}", probability=prob))
        candidates.sort(key=lambda item: item.probability, reverse=True)
        return candidates[:limit]
