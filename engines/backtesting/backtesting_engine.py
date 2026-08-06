from __future__ import annotations

from engines.training.training_engine import TrainingEngine


class BacktestingEngine:

    def __init__(self):

        self.training = TrainingEngine()

    def run(
        self,
        historical_matches: list,
    ):

        return {
            "matches": len(historical_matches),
            "accuracy": 0.0,
            "roi": 0.0,
            "yield": 0.0,
            "trained": False,
        }
