from engines.xg.xg_engine import XGEngine


def test_xg_engine():

    engine = XGEngine()

    result = engine.predict({})

    assert isinstance(result, dict)

    assert "home_xg" in result
    assert "away_xg" in result
    assert "total_xg" in result
