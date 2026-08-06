from __future__ import annotations

from engines.fusion.fusion_engine import FusionEngine


class RatingEngine:

    def __init__(self):

        self.fusion = FusionEngine()

    def calculate(
        self,
        features: dict,
    ):

        fused = self.fusion.fuse(features)

        return {
            "team_strength": 0.0,
            "attack_rating": 0.0,
            "defense_rating": 0.0,
            "confidence": 0.0,
            "fusion": fused,
        }
