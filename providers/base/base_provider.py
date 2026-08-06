from __future__ import annotations

from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def get_match(self, match_id: int):
        ...

    @abstractmethod
    def get_team(self, team_id: int):
        ...

    @abstractmethod
    def get_player(self, player_id: int):
        ...

    @abstractmethod
    def get_statistics(self, fixture_id: int):
        ...
