from __future__ import annotations

from engines.weights.weight_engine import WeightEngine


class FusionEngine:

    def __init__(self):

        self.weights = WeightEngine()

    def fuse(
        self,
        features: dict,
    ):

        return {
            "features": features,
            "weights": self.weights.get(),
        }
