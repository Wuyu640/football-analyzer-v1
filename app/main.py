from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from core.brain import FootballBrain

app = FastAPI(
    title="Football Analyzer V1",
    version="1.0.0",
)

brain = FootballBrain()

app.mount("/web", StaticFiles(directory="web"), name="web")


class AnalyzeRequest(BaseModel):
    league: str
    season: str
    home_team: str
    away_team: str
    match_date: str


@app.get("/")
def home():
    return FileResponse("web/index.html")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/analyze")
def analyze(request: AnalyzeRequest):

    return brain.analyze(
        league=request.league,
        season=request.season,
        home_team=request.home_team,
        away_team=request.away_team,
        match_date=request.match_date,
    )
