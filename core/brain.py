from __future__ import annotations

from engines.data.data_engine import DataEngine
from engines.context.context_engine import ContextEngine
from engines.squad.squad_engine import SquadEngine
from engines.form.form_engine import FormEngine
from engines.style.style_engine import StyleEngine
from engines.matchup.matchup_engine import MatchupEngine
from engines.simulator.simulator_engine import SimulatorEngine
from engines.offensive.offensive_engine import OffensiveEngine
from engines.predictions.prediction_engine import PredictionEngine
from engines.confidence.confidence_engine import ConfidenceEngine
from engines.output.output_engine import OutputEngine


class FootballBrain:

    def __init__(self):

        self.data = DataEngine()
        self.context = ContextEngine()
        self.squad = SquadEngine()
        self.form = FormEngine()
        self.style = StyleEngine()
        self.matchup = MatchupEngine()
        self.simulator = SimulatorEngine()
        self.offensive = OffensiveEngine()
        self.prediction = PredictionEngine()
        self.confidence = ConfidenceEngine()
        self.output = OutputEngine()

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

        simulation = self.simulator.simulate(
            context,
            squad,
            form,
            style,
            matchup,
        )

        offensive = self.offensive.analyze(
            context,
            squad,
            form,
            style,
            matchup,
        )

        prediction = self.prediction.predict(
            offensive["home_xg"],
            offensive["away_xg"],
            context,
            style,
            matchup,
            form,
        )

        confidence = self.confidence.evaluate(
            context,
            squad,
            form,
            style,
            matchup,
            offensive,
            prediction,
            prediction,
        )

        return self.output.generate(
            {
                "match": {
                    "league": league,
                    "season": season,
                    "home": home_team,
                    "away": away_team,
                },
                "context": context,
                "squad": squad,
                "form": form,
                "style": style,
                "matchup": matchup,
                "simulation": simulation,
                "offensive": offensive,
                "prediction": prediction,
                "confidence": confidence,
            }
        )
