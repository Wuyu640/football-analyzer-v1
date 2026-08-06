from __future__ import annotations

from engines.matchup.modules.style_matchup import StyleMatchupModule


class MatchupEngine:

    def __init__(self):

        self.style_matchup = StyleMatchupModule()

    def analyze(
        self,
        context,
        squad,
        form,
        style,
    ):

        return {
            "style_matchup": self.style_matchup.evaluate(
                context,
                squad,
                form,
                style,
            ),
        }
