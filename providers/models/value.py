from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ValueBet:

    market: str

    selection: str

    probability: float

    odds: float

    expected_value: float

    stake: float = 0.0
