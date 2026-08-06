from engines.fusion.fusion_engine import FusionEngine


def test_fusion_engine():

    engine = FusionEngine()

    features = {
        "xg": {},
        "form": {},
        "style": {},
        "context": {},
    }

    result = engine.fuse(features)

    assert isinstance(result, dict)

    assert "features" in result
    assert "weights" in result

    assert result["features"] == features
