from __future__ import annotations

from engines.tactical.tactical_engine import TacticalEngine
from engines.xg.xg_engine import XGEngine


class ExpectedScoreEngine:

    def __init__(self):

        self.tactical = TacticalEngine()
        self.xg = XGEngine()

    def calculate(
        self,
        features: dict,
        home_style: dict,
        away_style: dict,
    ):

        tactical = self.tactical.analyze(
            home_style,
            away_style,
        )

        xg = self.xg.predict(features)

        return {
            "home_xg": xg["home_xg"],
            "away_xg": xg["away_xg"],
            "tactical": tactical,
        }
