from __future__ import annotations


class TransitionsModule:

    def evaluate(self, match) -> dict:

        return {
            "home_transition_speed": 0.0,
            "away_transition_speed": 0.0,
            "home_counter_attack": 0.0,
            "away_counter_attack": 0.0,
            "score": 0.0,
        }
