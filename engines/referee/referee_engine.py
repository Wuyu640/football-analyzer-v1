from __future__ import annotations


class RefereeEngine:

    def analyze(
        self,
        referee_name: str,
    ):

        return {
            "name": referee_name,
            "yellow_cards_per_match": 0.0,
            "red_cards_per_match": 0.0,
            "penalties_per_match": 0.0,
            "strictness": 0.0,
        }
