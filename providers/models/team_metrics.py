from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class TeamMetrics:

    attack: float = 0.0

    defense: float = 0.0

    midfield: float = 0.0

    goalkeeper: float = 0.0

    pressing: float = 0.0

    creativity: float = 0.0

    finishing: float = 0.0

    set_pieces: float = 0.0

    consistency: float = 0.0

    momentum: float = 0.0
