from engines.rating.rating_engine import RatingEngine


def test_rating_engine():

    engine = RatingEngine()

    result = engine.calculate({})

    assert isinstance(result, dict)

    assert "team_strength" in result
    assert "attack_rating" in result
    assert "defense_rating" in result
    assert "confidence" in result
    assert "fusion" in result
