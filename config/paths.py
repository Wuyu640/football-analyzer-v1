from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data"

CACHE = DATA / "provider_cache"

HISTORY = DATA / "history"

LOGS = ROOT / "logs"

MODELS = ROOT / "models"

TESTS = ROOT / "tests"

WEB = ROOT / "web"
