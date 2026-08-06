from __future__ import annotations

from engines.scoring.models.goal_distribution import GoalDistribution


class OverEngine:

    def calculate(self, ranked_scores) -> GoalDistribution:

        over15 = 0.0
        over25 = 0.0
        over35 = 0.0

        for score in ranked_scores:

            home, away = map(int, score.score.split("-"))

            total = home + away

            if total >= 2:
                over15 += score.probability

            if total >= 3:
                over25 += score.probability

            if total >= 4:
                over35 += score.probability

        over15 = min(max(over15, 0.0), 1.0)
        over25 = min(max(over25, 0.0), 1.0)
        over35 = min(max(over35, 0.0), 1.0)

        return GoalDistribution(
            over_15=round(over15, 6),
            over_25=round(over25, 6),
            over_35=round(over35, 6),
            under_15=round(1 - over15, 6),
            under_25=round(1 - over25, 6),
            under_35=round(1 - over35, 6),
        )
