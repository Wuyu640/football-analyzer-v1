from __future__ import annotations

from providers.football_data.client import FootballDataClient


class LeaguesEndpoint:

    def __init__(self):

        self.client = FootballDataClient()

    def standings(
        self,
        competition: str,
        season: int,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/competitions/{competition}/standings",
            headers=self.client.headers,
            params={
                "season": season,
            },
        )

    def matches(
        self,
        competition: str,
        season: int,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/competitions/{competition}/matches",
            headers=self.client.headers,
            params={
                "season": season,
            },
        )
