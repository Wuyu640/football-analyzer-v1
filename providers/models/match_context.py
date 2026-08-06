from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MatchContext:

    league: str

    season: str

    match_date: str

    referee: str = ""

    weather: str = ""

    importance: float = 0.0

    expected_tempo: float = 0.0

    volatility: float = 0.0
