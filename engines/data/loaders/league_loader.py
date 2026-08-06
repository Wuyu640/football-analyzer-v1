from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class League:
    id: str
    name: str
    country: str


class LeagueLoader:

    SUPPORTED = {
        "laliga": League(
            id="laliga",
            name="LaLiga",
            country="Spain",
        ),
        "premier": League(
            id="premier",
            name="Premier League",
            country="England",
        ),
    }

    def get(self, league: str) -> League:

        key = league.strip().lower()

        if key in self.SUPPORTED:
            return self.SUPPORTED[key]

        raise ValueError(f"League '{league}' not supported.")
