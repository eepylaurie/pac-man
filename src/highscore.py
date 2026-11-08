"""Persistent highscore manager for the Pac-Man game."""

import json
from dataclasses import dataclass
from pathlib import Path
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


class HighscoreManager:
    """Manage loading, saving and updating highscores."""

    def __init__(self, file_path: Path) -> None:
        """Initialize the highscore manager."""
        self.file_path = file_path
        self.entries: list[HighscoreEntry] = []
        self.load()

    def load(self) -> None:
        """Load valid highscores from the JSON file."""
        self.entries = []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except (
            FileNotFoundError,
            json.JSONDecodeError,
            OSError,
            UnicodeDecodeError,
        ):
            return

        if not isinstance(data, list):
            return

        for entry in data:
            valid_entry = self.validate_entry(entry)

            if valid_entry is not None:
                self.entries.append(valid_entry)

        self.entries.sort(key=lambda entry: entry.score, reverse=True)
        self.entries = self.entries[:MAX_HIGHSCORES]

    def save(self) -> None:
        """Save highscores to the JSON file."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        data = [
            {"name": entry.name, "score": entry.score}
            for entry in self.entries
        ]

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def add_score(self, name: str, score: int) -> None:
        """Add a new score to the leaderboard."""
        if not validate_player_name(name):
            raise ValueError("Invalid player name.")

        if not isinstance(score, int) or isinstance(score, bool) or score < 0:
            raise ValueError("Invalid score.")

        self.entries.append(HighscoreEntry(name=name.strip(), score=score))
        self.entries.sort(key=lambda entry: entry.score, reverse=True)
        self.entries = self.entries[:MAX_HIGHSCORES]

        self.save()

    def get_top_scores(self) -> list[HighscoreEntry]:
        """Return the top highscore entries."""
        return self.entries.copy()

    def validate_entry(self, entry: object) -> HighscoreEntry | None:
        """Validate a highscore entry from JSON data."""
        if not isinstance(entry, dict):
            return None

        name = entry.get("name")
        score = entry.get("score")

        if not isinstance(name, str):
            return None

        if not validate_player_name(name):
            return None

        if not isinstance(score, int) or isinstance(score, bool):
            return None

        if score < 0:
            return None

        return HighscoreEntry(name=name.strip(), score=score)
