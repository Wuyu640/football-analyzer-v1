from engines.features.feature_engine import FeatureEngine


def test_feature_engine():

    engine = FeatureEngine()

    result = engine.extract()

    assert isinstance(result, dict)

    assert "xg" in result
    assert "form" in result
    assert "style" in result
    assert "context" in result
