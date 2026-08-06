from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ExpectedGoals:

    home_xg: float = 0.0
    away_xg: float = 0.0

    total_xg: float = 0.0

    home_attacking_strength: float = 0.0
    away_attacking_strength: float = 0.0

    home_defensive_strength: float = 0.0
    away_defensive_strength: float = 0.0
