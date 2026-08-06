from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MatchStatistics:

    possession_home: float = 0.0
    possession_away: float = 0.0

    shots_home: int = 0
    shots_away: int = 0

    shots_on_target_home: int = 0
    shots_on_target_away: int = 0

    corners_home: int = 0
    corners_away: int = 0

    fouls_home: int = 0
    fouls_away: int = 0

    yellow_home: int = 0
    yellow_away: int = 0

    red_home: int = 0
    red_away: int = 0

    xg_home: float = 0.0
    xg_away: float = 0.0
