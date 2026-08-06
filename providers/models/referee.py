from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Referee:

    id: int

    name: str

    nationality: str

    matches: int = 0

    yellow_cards_per_match: float = 0.0

    red_cards_per_match: float = 0.0

    penalties_per_match: float = 0.0

    fouls_per_match: float = 0.0
