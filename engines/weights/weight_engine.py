from __future__ import annotations


class WeightEngine:

    def __init__(self):

        self.weights = {
            "xg": 0.25,
            "form": 0.20,
            "style": 0.15,
            "context": 0.15,
            "lineups": 0.10,
            "injuries": 0.05,
            "referee": 0.03,
            "weather": 0.03,
            "market": 0.04,
        }

    def get(self):

        return self.weights.copy()
