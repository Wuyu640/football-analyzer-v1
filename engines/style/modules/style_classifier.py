from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TeamStyle:

    possession: float = 0.0
    pressing: float = 0.0
    tempo: float = 0.0
    directness: float = 0.0
    width: float = 0.0
    transitions: float = 0.0
    defensive_line: float = 0.0
    aggression: float = 0.0


class StyleClassifier:

    def classify(self, statistics: dict) -> TeamStyle:

        return TeamStyle()
