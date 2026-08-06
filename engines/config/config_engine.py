from __future__ import annotations

import os

from dotenv import load_dotenv


class ConfigEngine:

    def __init__(self):

        load_dotenv()

    @property
    def football_data_key(self):

        return os.getenv("FOOTBALL_DATA_API_KEY", "")

    @property
    def api_football_key(self):

        return os.getenv("API_FOOTBALL_KEY", "")

    @property
    def environment(self):

        return os.getenv("ENVIRONMENT", "development")
