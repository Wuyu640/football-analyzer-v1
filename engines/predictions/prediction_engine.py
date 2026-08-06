from __future__ import annotations

from engines.predictions.score_engine import ScoreEngine
from engines.predictions.over_engine import OverEngine


class PredictionEngine:

    def __init__(self):

        self.score_engine = ScoreEngine()
        self.over_engine = OverEngine()

    def predict(
        self,
        home_xg: float,
        away_xg: float,
        context: dict,
        style: dict,
        matchup: dict,
        form: dict,
    ):

        scores = self.score_engine.predict(
            home_xg,
            away_xg,
            context,
            style,
            matchup,
            form,
            top_n=20,
        )

        goals = self.over_engine.calculate(scores)

        return {
            "scores": scores,
            "goals": goals,
        }
