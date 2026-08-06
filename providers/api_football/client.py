from __future__ import annotations

import os

from providers.base.base_provider import BaseProvider
from providers.utils.http_client import HttpClient


class APIFootballClient(BaseProvider):

    BASE_URL = "https://v3.football.api-sports.io"

    def __init__(self):

        self.http = HttpClient()

        self.headers = {
            "x-apisports-key": os.getenv("API_FOOTBALL_KEY", "")
        }

    def get_match(self, match_id: int):

        return self.http.get(
            f"{self.BASE_URL}/fixtures",
            headers=self.headers,
            params={"id": match_id},
        )

    def get_team(self, team_id: int):

        return self.http.get(
            f"{self.BASE_URL}/teams",
            headers=self.headers,
            params={"id": team_id},
        )

    def get_player(self, player_id: int):

        return self.http.get(
            f"{self.BASE_URL}/players",
            headers=self.headers,
            params={"id": player_id},
        )

    def get_statistics(self, fixture_id: int):

        return self.http.get(
            f"{self.BASE_URL}/fixtures/statistics",
            headers=self.headers,
            params={"fixture": fixture_id},
        )
