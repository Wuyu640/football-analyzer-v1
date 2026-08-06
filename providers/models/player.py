from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Player:

    id: int

    name: str

    firstname: str = ""

    lastname: str = ""

    age: int | None = None

    nationality: str = ""

    position: str = ""

    number: int | None = None

    height: str = ""

    weight: str = ""

    injured: bool = False
