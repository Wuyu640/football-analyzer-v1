from __future__ import annotations


TRAINING = {
    "learning_rate": 0.01,
    "batch_size": 128,
    "epochs": 50,
    "validation_split": 0.20,
    "early_stopping": True,
    "patience": 5,
}

BACKTEST = {
    "simulations": 10000,
    "min_matches": 500,
}
