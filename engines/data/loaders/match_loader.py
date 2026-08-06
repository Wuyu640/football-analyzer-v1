from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MatchInfo:
    league: str
    season: str
    home_team: str
    away_team: str
    match_date: str


class MatchLoader:

    def load(
        self,
        league: str,
        season: str,
        home_team: str,
        away_team: str,
        match_date: str,
    ) -> MatchInfo:

        return MatchInfo(
            league=league,
            season=season,
            home_team=home_team,
            away_team=away_team,
            match_date=match_date,
        )
