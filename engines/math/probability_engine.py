from __future__ import annotations


class ProbabilityEngine:

    def calculate(
        self,
        offensive_projection,
    ) -> dict:

        return {
            "home_goal_distribution": [],
            "away_goal_distribution": [],
            "joint_distribution": [],
            "adjustment_factor": 1.0,
        }
