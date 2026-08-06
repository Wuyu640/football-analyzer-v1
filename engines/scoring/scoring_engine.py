from __future__ import annotations

from engines.scoring.adjustments.context_adjustment import ContextAdjustment
from engines.scoring.adjustments.style_adjustment import StyleAdjustment
from engines.scoring.adjustments.matchup_adjustment import MatchupAdjustment
from engines.scoring.adjustments.form_adjustment import FormAdjustment
from engines.scoring.distributions.bivariate_poisson import BivariatePoisson


class ScoringEngine:

    def __init__(self):

        self.context = ContextAdjustment()
        self.style = StyleAdjustment()
        self.matchup = MatchupAdjustment()
        self.form = FormAdjustment()
        self.distribution = BivariatePoisson()

    def calculate(
        self,
        home_xg: float,
        away_xg: float,
        context: dict,
        style: dict,
        matchup: dict,
        form: dict,
    ):

        home_xg, away_xg = self.context.apply(home_xg, away_xg, context)
        home_xg, away_xg = self.style.apply(home_xg, away_xg, style)
        home_xg, away_xg = self.matchup.apply(home_xg, away_xg, matchup)
        home_xg, away_xg = self.form.apply(home_xg, away_xg, form)

        return self.distribution.generate(
            home_xg,
            away_xg,
        )
