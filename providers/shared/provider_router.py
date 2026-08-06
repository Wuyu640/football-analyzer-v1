from __future__ import annotations

from providers.cache.cache import ProviderCache
from providers.football_data.client import FootballDataClient
from providers.api_football.client import APIFootballClient


class ProviderRouter:

    def __init__(self):

        self.cache = ProviderCache()

        self.primary_provider = FootballDataClient()
        self.secondary_provider = APIFootballClient()

    def primary(self):

        return self.primary_provider

    def fallback(self):

        return self.secondary_provider

    def cached_get(self, key: str, loader):

        cached = self.cache.get(key)

        if cached is not None:
            return cached

        data = loader()

        self.cache.set(key, data)

        return data
