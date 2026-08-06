from __future__ import annotations


class BayesianEngine:

    def update(
        self,
        prior: dict,
        evidence: dict,
    ):

        return {
            "posterior": prior,
            "evidence_used": list(evidence.keys()),
            "confidence": 0.0,
        }
