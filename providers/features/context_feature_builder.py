from __future__ import annotations

from providers.models.team_context import TeamContext


class ContextFeatureBuilder:

    def build(self) -> TeamContext:

        return TeamContext(team_id=0)
