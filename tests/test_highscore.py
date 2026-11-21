import json
from pathlib import Path

import pytest

from src.highscore import (
    MAX_HIGHSCORES,
    HighscoreEntry,
    HighscoreManager,
    validate_player_name,
)


@pytest.mark.parametrize(
    "name",
    [
        "Laurie",
        "Sara123",
        "Laurie M",
        "1234567890",
    ],
)
def test_valid_player_names(name: str) -> None:
    assert validate_player_name(name) is True


def test_player_name_with_surrounding_spaces() -> None:
    assert validate_player_name("  Laurie  ") is True


@pytest.mark.parametrize(
    "name",
    [
        "",
        "   ",
        "VeryLongName",
        "Laurie!",
        "Laurie@123",
        "Laurie_123",
    ],
)
def test_invalid_player_names(name: str) -> None:
    assert validate_player_name(name) is False


def test_non_string_player_name() -> None:
    assert validate_player_name(123) is False


def test_validate_valid_entry(tmp_path: Path) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")

    result = manager.validate_entry(
        {
            "name": "Laurie",
            "score": 1500,
        }
    )

    assert result == HighscoreEntry(name="Laurie", score=1500)


def test_validate_zero_score(tmp_path: Path) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")

    result = manager.validate_entry(
        {
            "name": "Laurie",
            "score": 0,
        }
    )

    assert result == HighscoreEntry(name="Laurie", score=0)


@pytest.mark.parametrize(
    "entry",
    [
        None,
        "Laurie",
        123,
        [],
        {"name": "Laurie"},
        {"score": 1500},
        {"name": "Laurie!", "score": 1500},
        {"name": "Laurie", "score": -1},
        {"name": "Laurie", "score": "1500"},
        {"name": "Laurie", "score": True},
    ],
)
def test_validate_invalid_entry(
    tmp_path: Path,
    entry: object,
) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")

    assert manager.validate_entry(entry) is None


def test_load_missing_file(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"

    manager = HighscoreManager(file_path)

    assert manager.entries == []
    assert not file_path.exists()


def test_load_valid_file(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"

    data = [
        {"name": "Laurie", "score": 1500},
        {"name": "Sara", "score": 1200},
    ]

    file_path.write_text(json.dumps(data), encoding="utf-8")

    manager = HighscoreManager(file_path)

    assert manager.entries == [
        HighscoreEntry(name="Laurie", score=1500),
        HighscoreEntry(name="Sara", score=1200),
    ]


def test_load_sorts_and_keeps_top_ten(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"

    data = [{"name": f"Player{i}", "score": i * 100} for i in range(1, 12)]

    file_path.write_text(json.dumps(data), encoding="utf-8")

    manager = HighscoreManager(file_path)

    assert len(manager.entries) == MAX_HIGHSCORES
    assert manager.entries[0].score == 1100
    assert manager.entries[-1].score == 200


def test_load_corrupted_file(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"

    file_path.write_text("this is not valid JSON", encoding="utf-8")

    manager = HighscoreManager(file_path)

    assert manager.entries == []


def test_load_non_list_json(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"

    data = {"name": "Laurie", "score": 1500}
    file_path.write_text(json.dumps(data), encoding="utf-8")

    manager = HighscoreManager(file_path)

    assert manager.entries == []


def test_load_mixed_entries(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"

    data = [
        {"name": "Laurie", "score": 1500},
        {"name": "Invalid!", "score": 1200},
        {"name": "Sara", "score": 1000},
        {"name": "Alex", "score": -5},
        {"name": "Max", "score": "800"},
    ]

    file_path.write_text(json.dumps(data), encoding="utf-8")

    manager = HighscoreManager(file_path)

    assert manager.entries == [
        HighscoreEntry(name="Laurie", score=1500),
        HighscoreEntry(name="Sara", score=1000),
    ]


def test_load_invalid_encoding(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"
    file_path.write_bytes(b"\xff\xfe\xfa")

    manager = HighscoreManager(file_path)

    assert manager.entries == []


def test_save_creates_file(tmp_path: Path) -> None:
    file_path = tmp_path / "data" / "highscores.json"
    manager = HighscoreManager(file_path)

    manager.save()

    assert file_path.exists()


def test_save_entries(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"
    manager = HighscoreManager(file_path)
    manager.entries = [
        HighscoreEntry("Laurie", 1500),
        HighscoreEntry("Sara", 1200),
    ]

    manager.save()

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == [
        {"name": "Laurie", "score": 1500},
        {"name": "Sara", "score": 1200},
    ]


def test_add_score(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"
    manager = HighscoreManager(file_path)

    manager.add_score("Laurie", 1500)

    assert manager.entries == [HighscoreEntry("Laurie", 1500)]


def test_add_score_strips_player_name(tmp_path: Path) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")

    manager.add_score("  Laurie  ", 1500)

    assert manager.entries == [HighscoreEntry("Laurie", 1500)]


def test_add_score_sorts_entries(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"
    manager = HighscoreManager(file_path)

    manager.add_score("Laurie", 1000)
    manager.add_score("Sara", 2000)
    manager.add_score("Alex", 1500)

    assert manager.entries == [
        HighscoreEntry("Sara", 2000),
        HighscoreEntry("Alex", 1500),
        HighscoreEntry("Laurie", 1000),
    ]


def test_add_score_keeps_top_ten(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"
    manager = HighscoreManager(file_path)

    for score in range(1, 12):
        manager.add_score(f"Player{score}", score * 100)

    assert len(manager.entries) == MAX_HIGHSCORES
    assert manager.entries[0].score == 1100
    assert manager.entries[-1].score == 200


def test_add_score_invalid_name(tmp_path: Path) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")

    with pytest.raises(ValueError, match="Invalid player name"):
        manager.add_score("Laurie!", 1500)

    assert manager.entries == []


@pytest.mark.parametrize("score", [-1, 1.5, "1500", True])
def test_add_score_invalid_score(
    tmp_path: Path,
    score: object,
) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")

    with pytest.raises(ValueError, match="Invalid score"):
        manager.add_score("Laurie", score)  # type: ignore[arg-type]

    assert manager.entries == []


def test_add_score_saves_to_file(tmp_path: Path) -> None:
    file_path = tmp_path / "highscores.json"
    manager = HighscoreManager(file_path)

    manager.add_score("Laurie", 1500)

    new_manager = HighscoreManager(file_path)

    assert new_manager.entries == [HighscoreEntry("Laurie", 1500)]


def test_get_top_scores(tmp_path: Path) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")
    manager.add_score("Laurie", 1500)
    manager.add_score("Sara", 2000)

    result = manager.get_top_scores()

    assert result == [
        HighscoreEntry("Sara", 2000),
        HighscoreEntry("Laurie", 1500),
    ]


def test_get_top_scores_returns_copy(tmp_path: Path) -> None:
    manager = HighscoreManager(tmp_path / "highscores.json")
    manager.add_score("Laurie", 1500)

    result = manager.get_top_scores()
    result.clear()

    assert len(manager.entries) == 1
