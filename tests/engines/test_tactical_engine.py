from engines.tactical.tactical_engine import TacticalEngine


def test_tactical_engine():

    engine = TacticalEngine()

    result = engine.analyze(
        home_style={},
        away_style={},
    )

    assert isinstance(result, dict)

    assert "home_dominance" in result
    assert "away_dominance" in result
    assert "tempo" in result
    assert "pressing_advantage" in result
    assert "transition_advantage" in result
    assert "tactical_rating" in result
