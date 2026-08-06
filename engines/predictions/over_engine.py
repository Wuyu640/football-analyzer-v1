from core.types import MarketProjection


class OverEngine:
    def project(self, xg_home: float, xg_away: float) -> list[MarketProjection]:
        total = xg_home + xg_away
        return [
            MarketProjection(label="Over 1.5", probability=min(max((total - 1.2) / 2.5, 0.0), 1.0)),
            MarketProjection(label="Over 2.5", probability=min(max((total - 2.0) / 2.5, 0.0), 1.0)),
            MarketProjection(label="Over 3.5", probability=min(max((total - 3.0) / 2.5, 0.0), 1.0)),
        ]
