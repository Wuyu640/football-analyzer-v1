from __future__ import annotations

from providers.models.team_style import TeamStyle


class StyleFeatureBuilder:

    def build(self) -> TeamStyle:

        return TeamStyle()
