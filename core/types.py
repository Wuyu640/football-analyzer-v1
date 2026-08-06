from dataclasses import dataclass, field
from typing import Any


@dataclass
class MatchInput:
    home_team: str
    away_team: str
    league: str
    season: str | None = None


@dataclass
class TeamProfile:
    name: str
    attack: float = 0.0
    defense: float = 0.0
    midfield: float = 0.0
    goalkeeper: float = 0.0
    bench: float = 0.0
    coach: float = 0.0
    experience: float = 0.0
    mentality: float = 0.0
    style_tags: list[str] = field(default_factory=list)


@dataclass
class MatchContext:
    competition: str = ""
    importance: float = 0.0
    format_type: str = ""
    need_to_win: float = 0.0
    conservative_tendency: float = 0.0
    rest_days_home: int = 0
    rest_days_away: int = 0
    travel_load: float = 0.0
    weather_impact: float = 0.0
    pitch_impact: float = 0.0
    psychological_pressure: float = 0.0


@dataclass
class ScoreProbability:
    score: str
    probability: float


@dataclass
class MarketProjection:
    label: str
    probability: float


@dataclass
class AnalysisResult:
    match: MatchInput
    context: MatchContext | None = None
    home_profile: TeamProfile | None = None
    away_profile: TeamProfile | None = None
    xg_home: float = 0.0
    xg_away: float = 0.0
    scorelines: list[ScoreProbability] = field(default_factory=list)
    markets: list[MarketProjection] = field(default_factory=list)
    confidence: str = ""
    notes: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
