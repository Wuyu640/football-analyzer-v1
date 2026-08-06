from __future__ import annotations

from providers.features.team_feature_builder import TeamFeatureBuilder
from providers.features.context_feature_builder import ContextFeatureBuilder
from providers.features.style_feature_builder import StyleFeatureBuilder
from providers.features.form_feature_builder import FormFeatureBuilder
from providers.features.feature_builder import FeatureBuilder


class MatchFeaturePipeline:

    def __init__(self):

        self.team = TeamFeatureBuilder()
        self.context = ContextFeatureBuilder()
        self.style = StyleFeatureBuilder()
        self.form = FormFeatureBuilder()
        self.match = FeatureBuilder()

    def build(self):

        return {
            "team": self.team.build(),
            "context": self.context.build(),
            "style": self.style.build(),
            "form": self.form.build(),
            "match": self.match.build(),
        }
