from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Lineup:

    team_id: int

    formation: str

    starting_eleven: list[int] = field(default_factory=list)

    substitutes: list[int] = field(default_factory=list)

    rating: float = 0.0
