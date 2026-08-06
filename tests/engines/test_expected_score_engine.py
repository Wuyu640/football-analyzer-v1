from engines.expected.expected_score_engine import ExpectedScoreEngine


def test_expected_score_engine():

    engine = ExpectedScoreEngine()

    result = engine.calculate(
        {},
        {},
        {},
    )

    assert isinstance(result, dict)

    assert "home_xg" in result
    assert "away_xg" in result
    assert "tactical" in result
