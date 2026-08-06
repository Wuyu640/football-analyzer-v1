from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Player:

    id: int = 0
    name: str = ""
    position: str = ""
    age: int = 0
    minutes: int = 0
    goals: int = 0
    assists: int = 0
    available: bool = True


@dataclass
class Squad:

    home_players: list[Player] = field(default_factory=list)
    away_players: list[Player] = field(default_factory=list)


class PlayerLoader:

    def load(self) -> Squad:
        return Squad()
