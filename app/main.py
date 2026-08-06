from fastapi import FastAPI

from core.brain import FootballBrain

app = FastAPI()

brain = FootballBrain()


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze")
def analyze(payload: dict):

    result = brain.analyze(
        payload["league"],
        payload["season"],
        payload["home_team"],
        payload["away_team"],
        payload["match_date"],
    )

    return {
        "predictions": result,
        "markets": {},
        **result,
    }
