from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class MarketPrediction:

    market: str

    probability: float

    odds: float

    implied_probability: float

    expected_value: float

    confidence: float
