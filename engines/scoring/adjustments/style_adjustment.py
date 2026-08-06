from __future__ import annotations


class StyleAdjustment:

    MAX_ADJUSTMENT = 0.15

    def apply(
        self,
        home_xg: float,
        away_xg: float,
        style: dict,
    ) -> tuple[float, float]:

        profile = style.get("profile", None)

        if profile is None:
            return home_xg, away_xg

        modifier = (
            profile.tempo * 0.04
            + profile.directness * 0.03
            + profile.transitions * 0.03
            + profile.pressing * 0.02
        )

        modifier = max(
            -self.MAX_ADJUSTMENT,
            min(self.MAX_ADJUSTMENT, modifier),
        )

        home_xg *= 1.0 + modifier
        away_xg *= 1.0 + modifier

        return (
            round(home_xg, 3),
            round(away_xg, 3),
        )
