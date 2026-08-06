from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class TeamForm:

    team_id: int

    last_results: list[str] = field(default_factory=list)

    goals_for: int = 0

    goals_against: int = 0

    points: int = 0

    xg_for: float = 0.0

    xg_against: float = 0.0

    form_score: float = 0.0
