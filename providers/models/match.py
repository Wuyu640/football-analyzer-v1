from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Match:

    id: int

    league: str

    season: str

    home_team_id: int
    away_team_id: int

    home_team: str
    away_team: str

    utc_date: str

    status: str

    home_score: int | None = None
    away_score: int | None = None
