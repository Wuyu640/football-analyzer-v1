from __future__ import annotations


class WeatherModule:

    def evaluate(self, match) -> dict:

        return {
            "temperature": None,
            "rain": None,
            "wind": None,
            "pitch_condition": None,
            "weather_score": 0.0,
        }
