from engines.decision.decision_engine import DecisionEngine


def test_decision_engine():

    engine = DecisionEngine()

    result = engine.decide(
        prediction={},
        scenarios={},
    )

    assert isinstance(result, dict)

    assert "recommended_correct_scores" in result
    assert "recommended_overs" in result
    assert "confidence" in result
    assert "report" in result
