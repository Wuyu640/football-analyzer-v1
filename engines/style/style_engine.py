from __future__ import annotations

from engines.style.modules.pressing import PressingModule
from engines.style.modules.possession import PossessionModule
from engines.style.modules.transitions import TransitionsModule
from engines.style.modules.setpieces import SetPiecesModule
from engines.style.modules.tempo import TempoModule


class StyleEngine:

    def __init__(self):

        self.pressing = PressingModule()
        self.possession = PossessionModule()
        self.transitions = TransitionsModule()
        self.setpieces = SetPiecesModule()
        self.tempo = TempoModule()

    def analyze(self, match):

        return {
            "pressing": self.pressing.evaluate(match),
            "possession": self.possession.evaluate(match),
            "transitions": self.transitions.evaluate(match),
            "setpieces": self.setpieces.evaluate(match),
            "tempo": self.tempo.evaluate(match),
        }
