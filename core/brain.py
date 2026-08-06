from __future__ import annotations

from engines.data.data_engine import DataEngine
from engines.context.context_engine import ContextEngine
from engines.squad.squad_engine import SquadEngine
from engines.form.form_engine import FormEngine
from engines.style.style_engine import StyleEngine
from engines.matchup.matchup_engine import MatchupEngine
from engines.offensive.offensive_engine import OffensiveEngine
from engines.math.probability_engine import ProbabilityEngine
from engines.predictions.prediction_engine import PredictionEngine
from engines.confidence.confidence_engine import ConfidenceEngine
from engines.learning.learning_engine import LearningEngine


class FootballBrain:

    def __init__(self):

        self.data = DataEngine()
        self.context = ContextEngine()
        self.squad = SquadEngine()
        self.form = FormEngine()
        self.style = StyleEngine()
        self.matchup = MatchupEngine()
        self.offensive = OffensiveEngine()
        self.probability = ProbabilityEngine()
        self.prediction = PredictionEngine()
        self.confidence = ConfidenceEngine()
        self.learning = LearningEngine()

    def analyze(
        self,
        league: str,
        season: str,
        home_team: str,
        away_team: str,
        match_date: str,
    ):

        match = self.data.load_match(
            league,
            season,
            home_team,
            away_team,
            match_date,
        )

        context = self.context.analyze(match)
        squad = self.squad.analyze(match)
        form = self.form.analyze(match)
        style = self.style.analyze(match)

        matchup = self.matchup.analyze(
            context,
            squad,
            form,
            style,
        )

        offensive = self.offensive.analyze(
            context,
            squad,
            form,
            style,
            matchup,
        )

        probabilities = self.probability.calculate(
            offensive,
        )

        predictions = self.prediction.predict(
            probabilities,
        )

        confidence = self.confidence.evaluate(
            context,
            squad,
            form,
            style,
            matchup,
            offensive,
            probabilities,
            predictions,
        )

        return {
            "context": context,
            "squad": squad,
            "form": form,
            "style": style,
            "matchup": matchup,
            "offensive": offensive,
            "probabilities": probabilities,
            "predictions": predictions,
            "confidence": confidence,
        }
