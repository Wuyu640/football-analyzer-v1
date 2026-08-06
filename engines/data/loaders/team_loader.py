from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TeamData:
    name: str
    league: str
    country: str
    stadium: str = ""
    coach: str = ""


class TeamLoader:

    def load(
        self,
        name: str,
        league: str,
        country: str,
    ) -> TeamData:

        return TeamData(
            name=name,
            league=league,
            country=country,
        )
