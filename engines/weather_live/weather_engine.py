from __future__ import annotations


class WeatherEngine:

    def analyze(
        self,
        city: str,
        match_date: str,
    ):

        return {
            "city": city,
            "temperature": None,
            "humidity": None,
            "wind_speed": None,
            "rain_probability": None,
            "pitch_condition": None,
        }
