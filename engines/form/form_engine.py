from __future__ import annotations

from engines.form.modules.results import ResultsModule
from engines.form.modules.xg import XGModule
from engines.form.modules.consistency import ConsistencyModule


class FormEngine:

    def __init__(self):

        self.results = ResultsModule()
        self.xg = XGModule()
        self.consistency = ConsistencyModule()

    def analyze(self, match):

        return {
            "results": self.results.evaluate(match),
            "xg": self.xg.evaluate(match),
            "consistency": self.consistency.evaluate(match),
        }
