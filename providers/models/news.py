from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class News:

    title: str

    source: str

    published_at: str

    relevance: float = 0.0

    sentiment: float = 0.0
