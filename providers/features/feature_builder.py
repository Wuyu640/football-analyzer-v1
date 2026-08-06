from __future__ import annotations

from providers.models.match_features import MatchFeatures


class FeatureBuilder:

    def build(self) -> MatchFeatures:

        return MatchFeatures()
