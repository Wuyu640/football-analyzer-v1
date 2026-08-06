from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Injury:

    player_id: int

    player_name: str

    team_id: int

    injury_type: str

    expected_return: str

    status: str

    importance: float = 0.0
