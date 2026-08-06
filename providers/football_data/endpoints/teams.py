from __future__ import annotations

from providers.football_data.client import FootballDataClient


class TeamsEndpoint:

    def __init__(self):

        self.client = FootballDataClient()

    def by_id(
        self,
        team_id: int,
    ):

        return self.client.get_team(team_id)

    def squad(
        self,
        team_id: int,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/teams/{team_id}",
            headers=self.client.headers,
        )
