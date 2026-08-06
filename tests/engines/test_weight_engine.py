from engines.weights.weight_engine import WeightEngine


def test_weight_engine():

    engine = WeightEngine()

    weights = engine.get()

    assert isinstance(weights, dict)

    assert "xg" in weights
    assert "form" in weights
    assert "style" in weights
    assert "context" in weights

    assert abs(sum(weights.values()) - 1.0) < 1e-6
