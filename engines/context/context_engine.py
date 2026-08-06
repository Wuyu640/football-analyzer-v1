from __future__ import annotations

from engines.context.modules.competition import CompetitionModule
from engines.context.modules.motivation import MotivationModule
from engines.context.modules.rest import RestModule
from engines.context.modules.travel import TravelModule
from engines.context.modules.weather import WeatherModule
from engines.context.modules.pressure import PressureModule


class ContextEngine:

    def __init__(self):

        self.competition = CompetitionModule()
        self.motivation = MotivationModule()
        self.rest = RestModule()
        self.travel = TravelModule()
        self.weather = WeatherModule()
        self.pressure = PressureModule()

    def analyze(self, match):

        return {
            "competition": self.competition.evaluate(match),
            "motivation": self.motivation.evaluate(match),
            "rest": self.rest.evaluate(match),
            "travel": self.travel.evaluate(match),
            "weather": self.weather.evaluate(match),
            "pressure": self.pressure.evaluate(match),
        }
