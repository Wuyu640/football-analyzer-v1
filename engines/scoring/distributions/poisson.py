from __future__ import annotations

from math import exp, factorial


class Poisson:

    def probability(
        self,
        expected_goals: float,
        goals: int,
    ) -> float:

        if expected_goals <= 0:
            return 0.0

        return (
            (expected_goals ** goals)
            * exp(-expected_goals)
            / factorial(goals)
        )
