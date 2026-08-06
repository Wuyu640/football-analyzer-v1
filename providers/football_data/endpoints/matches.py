from __future__ import annotations

from providers.football_data.client import FootballDataClient


class MatchesEndpoint:

    def __init__(self):

        self.client = FootballDataClient()

    def by_id(
        self,
        match_id: int,
    ):

        return self.client.get_match(match_id)

    def by_date(
        self,
        date: str,
    ):

        return self.client.http.get(
            f"{self.client.BASE_URL}/matches",
            headers=self.client.headers,
            params={
                "date": date,
            },
        )
