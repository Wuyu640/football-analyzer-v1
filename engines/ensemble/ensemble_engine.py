from __future__ import annotations

from engines.xg.xg_engine import XGEngine


class EnsembleEngine:

    def __init__(self):

        self.xg = XGEngine()

    def predict(
        self,
        features: dict,
    ):

        xg = self.xg.predict(features)

        return {
            "prediction": xg,
            "ensemble_score": 0.0,
            "models_used": [
                "xg",
            ],
        }
