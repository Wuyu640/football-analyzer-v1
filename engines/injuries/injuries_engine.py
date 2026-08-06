from __future__ import annotations

from providers.api_football.client import APIFootballClient


class InjuriesEngine:

    def __init__(self):

        self.client = APIFootballClient()

    def analyze(
        self,
        team_id: int,
    ):

        return {
            "team_id": team_id,
            "injuries": [],
            "missing_starters": 0,
            "impact": 0.0,
        }
