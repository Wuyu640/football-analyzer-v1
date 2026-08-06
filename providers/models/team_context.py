from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class TeamContext:

    team_id: int

    motivation: float = 0.0

    fatigue: float = 0.0

    morale: float = 0.0

    pressure: float = 0.0

    injuries_impact: float = 0.0

    schedule_impact: float = 0.0

    weather_impact: float = 0.0

    overall_context: float = 0.0
