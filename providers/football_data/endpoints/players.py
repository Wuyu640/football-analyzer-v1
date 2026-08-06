from __future__ import annotations

from providers.football_data.client import FootballDataClient


class PlayersEndpoint:

    def __init__(self):

        self.client = FootballDataClient()

    def squad(
        self,
        team_id: int,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/teams/{team_id}",
            headers=self.client.headers,
        )

    def coach(
        self,
        team_id: int,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/teams/{team_id}",
            headers=self.client.headers,
        )
