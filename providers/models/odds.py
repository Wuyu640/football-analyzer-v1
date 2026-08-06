from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Odds:

    bookmaker: str

    home: float

    draw: float

    away: float

    over15: float = 0.0
    under15: float = 0.0

    over25: float = 0.0
    under25: float = 0.0

    over35: float = 0.0
    under35: float = 0.0
