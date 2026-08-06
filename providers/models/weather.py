from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Weather:

    city: str

    temperature: float = 0.0

    humidity: float = 0.0

    wind_speed: float = 0.0

    rain_probability: float = 0.0

    pitch_condition: str = ""
