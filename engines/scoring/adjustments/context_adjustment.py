from __future__ import annotations


class ContextAdjustment:

    MAX_ADJUSTMENT = 0.20

    def apply(
        self,
        home_xg: float,
        away_xg: float,
        context: dict,
    ) -> tuple[float, float]:

        modifier = float(context.get("context_score", 0.0))

        modifier = max(
            -self.MAX_ADJUSTMENT,
            min(self.MAX_ADJUSTMENT, modifier),
        )

        home_xg *= 1.0 + modifier
        away_xg *= 1.0 - modifier

        return (
            round(home_xg, 3),
            round(away_xg, 3),
        )
