from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    project_name: str = "Football Analyzer V1"
    version: str = "1.0.0"
    leagues: tuple[str, ...] = ("LaLiga", "Premier League")
    markets: tuple[str, ...] = ("correct_score_multi", "over_goals")


settings = Settings()
