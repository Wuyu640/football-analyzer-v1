from __future__ import annotations


class FormAdjustment:

    MAX_ADJUSTMENT = 0.10

    def apply(
        self,
        home_xg: float,
        away_xg: float,
        form: dict,
    ) -> tuple[float, float]:

        results = form.get("results", {})
        xg = form.get("xg", {})
        consistency = form.get("consistency", {})

        modifier = (
            float(results.get("score", 0.0))
            + float(xg.get("score", 0.0))
            + float(consistency.get("score", 0.0))
        ) / 3.0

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
