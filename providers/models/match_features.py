from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MatchFeatures:

    home_xg: float = 0.0
    away_xg: float = 0.0

    home_form: float = 0.0
    away_form: float = 0.0

    home_style: float = 0.0
    away_style: float = 0.0

    home_context: float = 0.0
    away_context: float = 0.0

    matchup_score: float = 0.0

    expected_goals: float = 0.0

    expected_corners: float = 0.0

    expected_cards: float = 0.0
