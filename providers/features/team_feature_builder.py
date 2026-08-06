from __future__ import annotations

from providers.models.team_metrics import TeamMetrics


class TeamFeatureBuilder:

    def build(self) -> TeamMetrics:

        return TeamMetrics()
