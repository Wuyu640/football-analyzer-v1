from engines.calibration.calibration_engine import CalibrationEngine


def test_calibration_engine():

    engine = CalibrationEngine()

    prediction = {
        "home_xg": 1.5,
        "away_xg": 1.2,
    }

    result = engine.calibrate(prediction)

    assert isinstance(result, dict)

    assert "prediction" in result
    assert "calibration_factor" in result
    assert "reliability" in result
