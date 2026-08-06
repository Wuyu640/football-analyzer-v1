from __future__ import annotations


class OddsEngine:

    def analyze(
        self,
        home_odds: float,
        draw_odds: float,
        away_odds: float,
    ):

        return {
            "home_odds": home_odds,
            "draw_odds": draw_odds,
            "away_odds": away_odds,
            "implied_home": 0.0,
            "implied_draw": 0.0,
            "implied_away": 0.0,
        }
