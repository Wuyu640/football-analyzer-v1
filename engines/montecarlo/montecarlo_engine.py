from __future__ import annotations

import random


class MonteCarloEngine:

    def simulate(
        self,
        home_xg: float,
        away_xg: float,
        simulations: int = 10000,
    ):

        return {
            "simulations": simulations,
            "home_win": 0.0,
            "draw": 0.0,
            "away_win": 0.0,
            "random_seed": random.randint(0, 999999),
        }
