"""Persistent highscore manager for the Pac-Man game."""

from dataclasses import dataclass
import re

MAX_HIGHSCORES: int = 10
MAX_NAME_LENGTH: int = 10


@dataclass
class HighscoreEntry:
    """Represent a single player's highscore."""

    name: str
    score: int


def validate_player_name(name: object) -> bool:
    """Check whether a player name is valid."""
    if not isinstance(name, str):
        return False

    name = name.strip()

    if not name or len(name) > MAX_NAME_LENGTH:
        return False

    return bool(re.fullmatch(r"[a-zA-Z0-9 ]+", name))
