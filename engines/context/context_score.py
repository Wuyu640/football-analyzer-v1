from dataclasses import dataclass


@dataclass
class ContextScore:
    competition: float = 0.0
    motivation: float = 0.0
    schedule: float = 0.0
    travel: float = 0.0
    weather: float = 0.0
    pressure: float = 0.0

    @property
    def total(self) -> float:
        return round(
            self.competition
            + self.motivation
            + self.schedule
            + self.travel
            + self.weather
            + self.pressure,
            2,
        )
