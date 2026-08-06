from engines.ensemble.ensemble_engine import EnsembleEngine


def test_ensemble_engine():

    engine = EnsembleEngine()

    result = engine.predict({})

    assert isinstance(result, dict)

    assert "prediction" in result
    assert "ensemble_score" in result
    assert "models_used" in result
