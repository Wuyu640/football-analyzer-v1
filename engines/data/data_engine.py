from __future__ import annotations

from providers.shared.provider_router import ProviderRouter
from providers.football_data.endpoints.matches import MatchesEndpoint
from providers.football_data.endpoints.teams import TeamsEndpoint
from providers.football_data.endpoints.statistics import StatisticsEndpoint


class DataEngine:

    def __init__(self):

        self.router = ProviderRouter()

        self.matches = MatchesEndpoint()
        self.teams = TeamsEndpoint()
        self.statistics = StatisticsEndpoint()

    def load_match(
        self,
        league: str,
        season: str,
        home_team: str,
        away_team: str,
        match_date: str,
    ):

        return {
            "league": league,
            "season": season,
            "home_team": home_team,
            "away_team": away_team,
            "match_date": match_date,
            "provider": "football-data",
            "raw": {},
        }
