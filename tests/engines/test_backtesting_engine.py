from engines.backtesting.backtesting_engine import BacktestingEngine


def test_backtesting_engine():

    engine = BacktestingEngine()

    result = engine.run(
        historical_matches=[],
    )

    assert isinstance(result, dict)

    assert result["matches"] == 0

    assert "accuracy" in result
    assert "roi" in result
    assert "yield" in result
    assert "trained" in result
