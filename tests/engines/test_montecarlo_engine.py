from engines.montecarlo.montecarlo_engine import MonteCarloEngine


def test_montecarlo_engine():

    engine = MonteCarloEngine()

    result = engine.simulate(
        home_xg=1.5,
        away_xg=1.2,
        simulations=1000,
    )

    assert isinstance(result, dict)

    assert result["simulations"] == 1000

    assert "home_win" in result
    assert "draw" in result
    assert "away_win" in result
