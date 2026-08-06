from __future__ import annotations

from core.types import AnalysisResult, MatchInput
from engines.context.context_engine import ContextEngine
from engines.squad.squad_engine import SquadEngine
from engines.form.form_engine import FormEngine
from engines.style.style_engine import StyleEngine
from engines.matchup.matchup_engine import MatchupEngine
from engines.offensive.offensive_engine import OffensiveEngine
from engines.predictions.score_engine import ScoreEngine
from engines.predictions.over_engine import OverEngine
from engines.confidence.confidence_engine import ConfidenceEngine


class MatchAnalyzer:
    def __init__(self) -> None:
        self.context_engine = ContextEngine()
        self.squad_engine = SquadEngine()
        self.form_engine = FormEngine()
        self.style_engine = StyleEngine()
        self.matchup_engine = MatchupEngine()
        self.offensive_engine = OffensiveEngine()
        self.score_engine = ScoreEngine()
        self.over_engine = OverEngine()
        self.confidence_engine = ConfidenceEngine()

    def analyze(self, match: MatchInput) -> AnalysisResult:
        context = self.context_engine.analyze(match)
        home_profile, away_profile = self.squad_engine.build_profiles(match)
        home_profile, away_profile = self.form_engine.evaluate(home_profile, away_profile)
        home_profile, away_profile = self.style_engine.evaluate(home_profile, away_profile)

        matchup = self.matchup_engine.evaluate(home_profile, away_profile)
        xg_home, xg_away = self.offensive_engine.project(home_profile, away_profile)

        scorelines = self.score_engine.top_scores(xg_home, xg_away)
        markets = self.over_engine.project(xg_home, xg_away)
        confidence = self.confidence_engine.level(len(scorelines))

        return AnalysisResult(
            match=match,
            context=context,
            home_profile=home_profile,
            away_profile=away_profile,
            xg_home=xg_home,
            xg_away=xg_away,
            scorelines=scorelines,
            markets=markets,
            confidence=confidence,
            notes=[matchup["summary"]],
            metadata={"matchup": matchup},
        )
