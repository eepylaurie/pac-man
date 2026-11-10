"""Configuration loader and validator for the Pac-Man game."""

from dataclasses import dataclass, field
import json
import os
from typing import Any


@dataclass
class LevelConfig:
    """Dimensions for a single maze level."""

    width: int = 19
    height: int = 19


@dataclass
class GameConfig:
    """Validated configuration parameters for the game."""

    highscore_filename: str = "highscores.json"
    width: int = 19
    height: int = 19
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90
    levels: list[LevelConfig] = field(default_factory=list)


KNOWN_KEYS: set[str] = {
    "highscore_filename",
    "level",
    "levels",
    "width",
    "height",
    "lives",
    "pacgum",
    "points_per_pacgum",
    "points_per_super_pacgum",
    "points_per_ghost",
    "seed",
    "level_max_time",
}


def strip_json_comments(raw_text: str) -> str:
    """Remove lines starting with # or // comments from JSON text.

    Args:
        raw_text: Raw configuration file content.

    Returns:
        Cleaned JSON string ready for parsing.
    """
    cleaned_lines: list[str] = []
    for line in raw_text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("#") or stripped.startswith("//"):
            continue
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines)


def _clamp_int(
    data: dict[str, Any],
    key: str,
    default: int,
    min_val: int,
    max_val: int,
) -> int:
    """Extract and clamp an integer setting from a dictionary.

    Args:
        data: Parsed JSON dictionary.
        key: Configuration key name.
        default: Fallback default integer value.
        min_val: Minimum allowed integer value.
        max_val: Maximum allowed integer value.

    Returns:
        Validated and clamped integer.
    """
    if key not in data:
        print(
            f"[CONFIG WARNING] Missing key '{key}'. "
            f"Using default value: {default}."
        )
        return default

    val = data[key]
    if isinstance(val, bool) or not isinstance(val, int):
        print(
            f"[CONFIG WARNING] Invalid type for '{key}' ({val!r}). "
            f"Using default value: {default}."
        )
        return default

    if val < min_val or val > max_val:
        clamped = max(min_val, min(max_val, val))
        print(
            f"[CONFIG WARNING] Value for '{key}' ({val}) out of range "
            f"[{min_val}, {max_val}]. Clamped to {clamped}."
        )
        return clamped

    return val


def load_config(filepath: str) -> GameConfig:
    """Load, validate, and clamp the game configuration from a JSON file.

    Args:
        filepath: Path to the configuration JSON file.

    Returns:
        A fully populated and safe GameConfig instance.

    Raises:
        ValueError: If the file path is not a valid .json file or is missing.
    """
    if not filepath.lower().endswith(".json"):
        raise ValueError(
            f"Configuration file '{filepath}' must have a .json extension."
        )
    if not os.path.isfile(filepath):
        raise ValueError(f"Configuration file '{filepath}' does not exist.")

    try:
        with open(filepath, "r", encoding="utf-8") as file_handle:
            raw_content = file_handle.read()
    except OSError as exc:
        raise ValueError(
            f"Unable to read configuration file '{filepath}': {exc}"
        ) from exc

    cleaned = strip_json_comments(raw_content)
    try:
        parsed: Any = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        print(
            f"[CONFIG WARNING] Malformed JSON in '{filepath}' "
            f"(line {exc.lineno}): {exc.msg}. Falling back to safe defaults."
        )
        parsed = {}

    if not isinstance(parsed, dict):
        print(
            "[CONFIG WARNING] Root JSON element must be an object. "
            "Using safe defaults."
        )
        parsed = {}

    for key in parsed:
        if key not in KNOWN_KEYS:
            print(f"[CONFIG WARNING] Ignoring unknown key '{key}'.")

    highscore_file = parsed.get("highscore_filename", "highscores.json")
    if not isinstance(highscore_file, str) or not highscore_file.strip():
        print(
            "[CONFIG WARNING] Invalid 'highscore_filename'. "
            "Using default 'highscores.json'."
        )
        highscore_file = "highscores.json"

    width = _clamp_int(parsed, "width", 19, 15, 35)
    height = _clamp_int(parsed, "height", 19, 15, 35)
    lives = _clamp_int(parsed, "lives", 3, 1, 99)
    pacgum = _clamp_int(parsed, "pacgum", 42, 1, 500)
    pts_pacgum = _clamp_int(parsed, "points_per_pacgum", 10, 1, 10000)
    pts_super = _clamp_int(parsed, "points_per_super_pacgum", 50, 1, 10000)
    pts_ghost = _clamp_int(parsed, "points_per_ghost", 200, 1, 10000)
    seed = _clamp_int(parsed, "seed", 42, 1, 999999)
    max_time = _clamp_int(parsed, "level_max_time", 90, 10, 600)

    levels = [LevelConfig(width=width, height=height) for _ in range(10)]

    return GameConfig(
        highscore_filename=highscore_file.strip(),
        width=width,
        height=height,
        lives=lives,
        pacgum=pacgum,
        points_per_pacgum=pts_pacgum,
        points_per_super_pacgum=pts_super,
        points_per_ghost=pts_ghost,
        seed=seed,
        level_max_time=max_time,
        levels=levels,
    )
