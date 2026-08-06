from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Team:

    id: int

    name: str

    short_name: str

    tla: str

    country: str

    founded: int | None = None

    venue: str | None = None

    coach: str | None = None

    players: list[int] = field(default_factory=list)
