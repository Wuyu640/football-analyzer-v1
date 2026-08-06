from __future__ import annotations

from dataclasses import dataclass


@dataclass
class GoalDistribution:

    over_15: float = 0.0
    over_25: float = 0.0
    over_35: float = 0.0

    under_15: float = 0.0
    under_25: float = 0.0
    under_35: float = 0.0
