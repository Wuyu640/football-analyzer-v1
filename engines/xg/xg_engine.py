from __future__ import annotations

from engines.rating.rating_engine import RatingEngine


class XGEngine:

    def __init__(self):

        self.rating = RatingEngine()

    def predict(
        self,
        features: dict,
    ):

        rating = self.rating.calculate(features)

        return {
            "home_xg": 0.0,
            "away_xg": 0.0,
            "total_xg": 0.0,
            "rating": rating,
        }
