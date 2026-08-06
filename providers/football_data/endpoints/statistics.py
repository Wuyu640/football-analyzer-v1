from __future__ import annotations

from providers.football_data.client import FootballDataClient


class StatisticsEndpoint:

    def __init__(self):

        self.client = FootballDataClient()

    def team_matches(
        self,
        team_id: int,
        limit: int = 10,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/teams/{team_id}/matches",
            headers=self.client.headers,
            params={
                "limit": limit,
            },
        )
