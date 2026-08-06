from __future__ import annotations

from core.match_data import MatchData

from engines.data.loaders.provider_manager import ProviderManager
from engines.data.validators.data_validator import DataValidator
from engines.data.formatters.data_formatter import DataFormatter
from engines.data.cache.cache_engine import CacheEngine


class DataEngine:

    def __init__(self):

        self.providers = ProviderManager()
        self.validator = DataValidator()
        self.formatter = DataFormatter()
        self.cache = CacheEngine()

    def load_match(
        self,
        league: str,
        season: str,
        home_team: str,
        away_team: str,
        match_date: str,
    ) -> MatchData:

        return MatchData(
            league=league,
            season=season,
            home_team=home_team,
            away_team=away_team,
            match_date=match_date,
        )
