from __future__ import annotations

from math import exp, factorial


class PoissonEngine:
    def probability(self, lambda_home: float, lambda_away: float, home_goals: int, away_goals: int) -> float:
        p_home = (lambda_home ** home_goals) * exp(-lambda_home) / factorial(home_goals)
        p_away = (lambda_away ** away_goals) * exp(-lambda_away) / factorial(away_goals)
        return p_home * p_away
