from __future__ import annotations

from core.types import AnalysisResult


class ReportGenerator:
    def build(self, result: AnalysisResult) -> dict:
        return {
            "match": {
                "home_team": result.match.home_team,
                "away_team": result.match.away_team,
                "league": result.match.league,
                "season": result.match.season,
            },
            "context": result.context.__dict__ if result.context else None,
            "home_profile": result.home_profile.__dict__ if result.home_profile else None,
            "away_profile": result.away_profile.__dict__ if result.away_profile else None,
            "xg_home": result.xg_home,
            "xg_away": result.xg_away,
            "scorelines": [item.__dict__ for item in result.scorelines],
            "markets": [item.__dict__ for item in result.markets],
            "confidence": result.confidence,
            "notes": result.notes,
            "metadata": result.metadata,
        }
