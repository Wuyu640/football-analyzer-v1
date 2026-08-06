from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MatchupResult:

    home_advantage: float = 0.0
    away_advantage: float = 0.0

    possession_home: float = 50.0
    possession_away: float = 50.0

    tempo: float = 0.0

    open_game_probability: float = 0.0

    notes: list[str] = None


class StyleMatchupModule:

    def evaluate(
        self,
        context,
        squad,
        form,
        style,
    ) -> MatchupResult:

        return MatchupResult(notes=[])
