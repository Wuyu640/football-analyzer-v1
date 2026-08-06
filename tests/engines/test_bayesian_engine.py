from engines.bayesian.bayesian_engine import BayesianEngine


def test_bayesian_engine():

    engine = BayesianEngine()

    prior = {
        "home_win": 0.45,
        "draw": 0.28,
        "away_win": 0.27,
    }

    evidence = {
        "injuries": 0.10,
        "form": 0.20,
    }

    result = engine.update(
        prior,
        evidence,
    )

    assert isinstance(result, dict)

    assert "posterior" in result
    assert "evidence_used" in result
    assert "confidence" in result
