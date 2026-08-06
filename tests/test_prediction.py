from engines.predictions.prediction_engine import PredictionEngine


def test_prediction_engine():

    engine = PredictionEngine()

    result = engine.predict(
        home_xg=1.6,
        away_xg=1.1,
        context={"context_score":0},
        style={"profile":None},
        matchup={"style_matchup":None},
        form={
            "results":{"score":0},
            "xg":{"score":0},
            "consistency":{"score":0}
        }
    )

    assert len(result["scores"]) > 0

    assert result["goals"].over_15 >= 0
    assert result["goals"].over_25 >= 0
    assert result["goals"].over_35 >= 0
