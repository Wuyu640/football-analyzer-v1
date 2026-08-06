from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MatchStatistics:

    home_goals: int = 0
    away_goals: int = 0

    home_xg: float = 0.0
    away_xg: float = 0.0

    home_shots: int = 0
    away_shots: int = 0

    home_shots_on_target: int = 0
    away_shots_on_target: int = 0

    home_possession: float = 0.0
    away_possession: float = 0.0

    home_corners: int = 0
    away_corners: int = 0


class StatisticsLoader:

    def load(self) -> MatchStatistics:
        return MatchStatistics()
