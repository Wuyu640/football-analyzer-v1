from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_analyze():
    payload = {
        "league": "LaLiga",
        "season": "2026/27",
        "home_team": "Barcelona",
        "away_team": "Real Madrid",
        "match_date": "2026-10-25"
    }

    response = client.post("/analyze", json=payload)

    assert response.status_code == 200
