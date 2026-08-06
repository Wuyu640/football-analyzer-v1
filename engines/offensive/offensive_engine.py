from __future__ import annotations


class OffensiveEngine:

    def analyze(
        self,
        context,
        squad,
        form,
        style,
        matchup,
    ):

        home_xg = 1.35
        away_xg = 1.15

        return {
            "home_xg": home_xg,
            "away_xg": away_xg,
            "total_xg": home_xg + away_xg,
            "home_shots": round(home_xg * 8),
            "away_shots": round(away_xg * 8),
            "home_shots_on_target": round(home_xg * 3),
            "away_shots_on_target": round(away_xg * 3),
            "home_corners": round(home_xg * 2.2),
            "away_corners": round(away_xg * 2.2),
        }
