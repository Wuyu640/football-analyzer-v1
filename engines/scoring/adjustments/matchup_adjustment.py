from __future__ import annotations


class MatchupAdjustment:

    MAX_ADJUSTMENT = 0.15

    def apply(
        self,
        home_xg: float,
        away_xg: float,
        matchup: dict,
    ) -> tuple[float, float]:

        result = matchup.get("style_matchup", None)

        if result is None:
            return home_xg, away_xg

        modifier = result.home_advantage - result.away_advantage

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
