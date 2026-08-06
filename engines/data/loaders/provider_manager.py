from __future__ import annotations

from engines.data.loaders.league_loader import LeagueLoader
from engines.data.loaders.team_loader import TeamLoader
from engines.data.loaders.match_loader import MatchLoader
from engines.data.loaders.statistics_loader import StatisticsLoader
from engines.data.loaders.player_loader import PlayerLoader


class ProviderManager:

    def __init__(self) -> None:
        self.leagues = LeagueLoader()
        self.teams = TeamLoader()
        self.matches = MatchLoader()
        self.statistics = StatisticsLoader()
        self.players = PlayerLoader()
