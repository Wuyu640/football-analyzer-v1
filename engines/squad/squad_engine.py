from __future__ import annotations

from engines.squad.modules.goalkeeper import GoalkeeperModule
from engines.squad.modules.defense import DefenseModule
from engines.squad.modules.midfield import MidfieldModule
from engines.squad.modules.attack import AttackModule
from engines.squad.modules.bench import BenchModule
from engines.squad.modules.coach import CoachModule


class SquadEngine:

    def __init__(self):

        self.goalkeeper = GoalkeeperModule()
        self.defense = DefenseModule()
        self.midfield = MidfieldModule()
        self.attack = AttackModule()
        self.bench = BenchModule()
        self.coach = CoachModule()

    def analyze(self, match):

        return {
            "goalkeeper": self.goalkeeper.evaluate(match),
            "defense": self.defense.evaluate(match),
            "midfield": self.midfield.evaluate(match),
            "attack": self.attack.evaluate(match),
            "bench": self.bench.evaluate(match),
            "coach": self.coach.evaluate(match),
        }
