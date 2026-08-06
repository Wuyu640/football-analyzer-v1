from dataclasses import dataclass, field
from typing import Any


@dataclass
class MatchData:
    league: str
    season: str
    home_team: str
    away_team: str
    match_date: str

    context: dict[str, Any] = field(default_factory=dict)
    home_team_data: dict[str, Any] = field(default_factory=dict)
    away_team_data: dict[str, Any] = field(default_factory=dict)
    statistics: dict[str, Any] = field(default_factory=dict)
    players: dict[str, Any] = field(default_factory=dict)
