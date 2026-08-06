from __future__ import annotations

from engines.scoring.scoring_engine import ScoringEngine
from engines.scoring.models.score_distribution import ScoreDistribution


class ScoreEngine:

    def __init__(self):

        self.scoring = ScoringEngine()
        self.ranking = ScoreDistribution()

    def predict(
        self,
        home_xg: float,
        away_xg: float,
        context: dict,
        style: dict,
        matchup: dict,
        form: dict,
        top_n: int = 20,
    ):

        ranked = self.ranking.rank(
            self.scoring.calculate(
                home_xg,
                away_xg,
                context,
                style,
                matchup,
                form,
            )
        )

        return ranked[:top_n]
