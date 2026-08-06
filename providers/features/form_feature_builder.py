from __future__ import annotations

from providers.models.team_form import TeamForm


class FormFeatureBuilder:

    def build(self) -> TeamForm:

        return TeamForm(team_id=0)
