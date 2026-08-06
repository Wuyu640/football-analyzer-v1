from __future__ import annotations


class CalibrationEngine:

    def calibrate(
        self,
        prediction: dict,
    ):

        return {
            "prediction": prediction,
            "calibration_factor": 1.0,
            "reliability": 0.0,
        }
