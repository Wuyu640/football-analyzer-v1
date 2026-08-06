from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MatchSimulation:

    home_xg: float
    away_xg: float

    total_xg: float

    home_possession: float
    away_possession: float

    tempo: float

    home_shots: int
    away_shots: int

    home_shots_on_target: int
    away_shots_on_target: int

    expected_corners: int

    game_state: str


class SimulatorEngine:

    def simulate(
        self,
        context,
        squad,
        form,
        style,
        matchup,
    ) -> MatchSimulation:

        return MatchSimulation(
            home_xg=1.35,
            away_xg=1.15,
            total_xg=2.50,
            home_possession=52.0,
            away_possession=48.0,
            tempo=0.60,
            home_shots=11,
            away_shots=9,
            home_shots_on_target=4,
            away_shots_on_target=3,
            expected_corners=9,
            game_state="BALANCED",
        )
