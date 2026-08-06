from __future__ import annotations

import os

from providers.base.base_provider import BaseProvider
from providers.utils.http_client import HttpClient


class FootballDataClient(BaseProvider):

    BASE_URL = "https://api.football-data.org/v4"

    def __init__(self):

        self.http = HttpClient()

        self.headers = {
            "X-Auth-Token": os.getenv("FOOTBALL_DATA_API_KEY", "")
        }

    def get_match(self, match_id: int):

        return self.http.get(
            f"{self.BASE_URL}/matches/{match_id}",
            headers=self.headers,
        )

    def get_team(self, team_id: int):

        return self.http.get(
            f"{self.BASE_URL}/teams/{team_id}",
            headers=self.headers,
        )

    def get_player(self, player_id: int):

        raise NotImplementedError

    def get_statistics(self, fixture_id: int):

        raise NotImplementedError
