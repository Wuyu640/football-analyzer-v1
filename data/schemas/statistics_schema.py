from dataclasses import dataclass


@dataclass
class StatisticsSchema:
    goals_home: int = 0
    goals_away: int = 0

    xg_home: float = 0.0
    xg_away: float = 0.0

    shots_home: int = 0
    shots_away: int = 0

    shots_on_target_home: int = 0
    shots_on_target_away: int = 0

    possession_home: float = 0.0
    possession_away: float = 0.0

    corners_home: int = 0
    corners_away: int = 0
