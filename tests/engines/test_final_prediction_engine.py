from engines.final_prediction.final_prediction_engine import FinalPredictionEngine


def test_final_prediction_engine():

    engine = FinalPredictionEngine()

    result = engine.predict(
        prediction={
            "correct_scores": [],
            "overs": [],
        },
        consensus={
            "confidence": 0.0,
        },
    )

    assert isinstance(result, dict)

    assert "correct_scores" in result
    assert "overs" in result
    assert "risk" in result
    assert "final_confidence" in result
