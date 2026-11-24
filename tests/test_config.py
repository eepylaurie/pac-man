import json
from pathlib import Path

import pytest

from src.config import LevelConfig, load_config


def create_config_file(tmp_path: Path, content: str) -> str:
    """Create a temporary configuration file."""
    config_file = tmp_path / "config.json"
    config_file.write_text(content, encoding="utf-8")
    return str(config_file)


def test_default_config(tmp_path: Path) -> None:
    config_file = create_config_file(tmp_path, "{}")

    config = load_config(config_file)

    assert config.highscore_filename == "highscores.json"
    assert config.lives == 3
    assert config.pacgum == 42
    assert config.points_per_pacgum == 10
    assert config.points_per_super_pacgum == 50
    assert config.points_per_ghost == 200
    assert config.level_max_time == 90
    assert len(config.levels) == 10


def test_valid_config(tmp_path: Path) -> None:
    data = {
        "highscore_filename": "scores.json",
        "lives": 5,
        "pacgum": 30,
        "points_per_pacgum": 20,
        "points_per_super_pacgum": 100,
        "points_per_ghost": 300,
        "level_max_time": 120,
        "levels": [
            {"width": 21, "height": 23, "seed": 42},
            {"width": 25, "height": 27, "seed": 0},
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.highscore_filename == "scores.json"
    assert config.lives == 5
    assert config.pacgum == 30
    assert config.level_max_time == 120
    assert len(config.levels) == 10
    assert config.levels[0] == LevelConfig(21, 23, 42)
    assert config.levels[1] == LevelConfig(25, 27, 0)


def test_first_level_always_uses_seed_42(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 19, "height": 19, "seed": 0},
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[0].seed == 42


def test_first_level_ignores_custom_seed(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 19, "height": 19, "seed": 123},
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[0].seed == 42


def test_subsequent_levels_accept_random_seed(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 19, "height": 19, "seed": 42},
            {"width": 19, "height": 19, "seed": 0},
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[1].seed == 0


def test_subsequent_levels_accept_custom_seed(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 19, "height": 19, "seed": 42},
            {"width": 21, "height": 21, "seed": 123},
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[1].seed == 123


def test_levels_are_padded_to_ten(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 21, "height": 21, "seed": 42},
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert len(config.levels) == 10
    assert config.levels[0].width == 21
    assert config.levels[1] == LevelConfig(19, 19, 0)


def test_missing_levels_generate_defaults(tmp_path: Path) -> None:
    config_file = create_config_file(tmp_path, "{}")

    config = load_config(config_file)

    assert len(config.levels) == 10
    assert config.levels[0].seed == 42
    assert config.levels[1].seed == 0


def test_invalid_level_entry_uses_defaults(tmp_path: Path) -> None:
    data = {
        "levels": [
            "invalid",
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[0] == LevelConfig(19, 19, 42)


def test_different_level_dimensions(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 19, "height": 21},
            {"width": 25, "height": 27},
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[0].width == 19
    assert config.levels[0].height == 21
    assert config.levels[1].width == 25
    assert config.levels[1].height == 27


def test_integer_values_are_clamped(tmp_path: Path) -> None:
    data = {
        "lives": 0,
        "pacgum": 600,
        "levels": [
            {"width": 10, "height": 40},
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.lives == 1
    assert config.pacgum == 500
    assert config.levels[0].width == 15
    assert config.levels[0].height == 35


def test_boolean_values_use_defaults(tmp_path: Path) -> None:
    data = {
        "lives": True,
        "levels": [
            {"width": True, "height": False},
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.lives == 3
    assert config.levels[0].width == 19
    assert config.levels[0].height == 19


def test_unknown_keys_are_ignored(tmp_path: Path) -> None:
    data = {
        "unknown_setting": 123,
        "levels": [
            {"width": 19, "height": 19, "unknown": True},
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert len(config.levels) == 10
    assert config.levels[0].width == 19


def test_json_comments_are_supported(tmp_path: Path) -> None:
    content = """{
        # Player settings
        "lives": 5,
        // Level settings
        "levels": [
            {"width": 19, "height": 19}
        ]
    }"""
    config_file = create_config_file(tmp_path, content)

    config = load_config(config_file)

    assert config.lives == 5
    assert len(config.levels) == 10


def test_malformed_json_uses_defaults(tmp_path: Path) -> None:
    config_file = create_config_file(tmp_path, '{"lives": 3,}')

    config = load_config(config_file)

    assert config.lives == 3
    assert len(config.levels) == 10


def test_invalid_root_uses_defaults(tmp_path: Path) -> None:
    config_file = create_config_file(tmp_path, '["invalid"]')

    config = load_config(config_file)

    assert config.lives == 3
    assert len(config.levels) == 10


def test_invalid_utf8_raises_value_error(tmp_path: Path) -> None:
    config_file = tmp_path / "config.json"
    config_file.write_bytes(b"\xff\xfe\xfa")

    with pytest.raises(ValueError, match="not valid UTF-8"):
        load_config(str(config_file))


def test_missing_file_raises_value_error(tmp_path: Path) -> None:
    config_file = tmp_path / "missing.json"

    with pytest.raises(ValueError, match="does not exist"):
        load_config(str(config_file))


def test_invalid_file_extension_raises_value_error(tmp_path: Path) -> None:
    config_file = tmp_path / "config.txt"
    config_file.write_text("{}", encoding="utf-8")

    with pytest.raises(ValueError, match="extension"):
        load_config(str(config_file))


def test_non_integer_values_use_defaults(tmp_path: Path) -> None:
    data = {
        "lives": 3.5,
        "pacgum": "100",
        "points_per_pacgum": 12.5,
        "level_max_time": "120",
        "levels": [
            {
                "width": 20.5,
                "height": "25",
            },
            {
                "seed": "123",
            },
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.lives == 3
    assert config.pacgum == 42
    assert config.points_per_pacgum == 10
    assert config.level_max_time == 90
    assert config.levels[0].width == 19
    assert config.levels[0].height == 19
    assert config.levels[1].seed == 0


def test_integer_values_at_boundaries_are_accepted(
    tmp_path: Path,
) -> None:
    data = {
        "lives": 1,
        "pacgum": 500,
        "points_per_pacgum": 1,
        "points_per_super_pacgum": 10000,
        "points_per_ghost": 10000,
        "level_max_time": 600,
        "levels": [
            {"width": 15, "height": 35},
            {"seed": 999999},
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.lives == 1
    assert config.pacgum == 500
    assert config.points_per_pacgum == 1
    assert config.points_per_super_pacgum == 10000
    assert config.points_per_ghost == 10000
    assert config.level_max_time == 600
    assert config.levels[0].width == 15
    assert config.levels[0].height == 35
    assert config.levels[1].seed == 999999


def test_level_seeds_are_clamped(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"seed": 123},
            {"seed": -10},
            {"seed": 1000000},
        ],
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.levels[0].seed == 42
    assert config.levels[1].seed == 0
    assert config.levels[2].seed == 999999


@pytest.mark.parametrize(
    "filename",
    ["", "   ", 123, None, True],
)
def test_invalid_highscore_filename_uses_default(
    tmp_path: Path,
    filename: object,
) -> None:
    data = {"highscore_filename": filename}
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.highscore_filename == "highscores.json"


def test_comment_markers_inside_strings_are_preserved(
    tmp_path: Path,
) -> None:
    data = {
        "highscore_filename": "scores//backup.json",
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert config.highscore_filename == "scores//backup.json"


def test_empty_levels_list_generates_defaults(tmp_path: Path) -> None:
    data: dict[str, object] = {"levels": []}
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert len(config.levels) == 10
    assert config.levels[0] == LevelConfig(19, 19, 42)
    assert config.levels[1] == LevelConfig(19, 19, 0)


@pytest.mark.parametrize(
    "levels",
    ["invalid", 123, None, {"width": 19}],
)
def test_invalid_levels_type_generates_defaults(
    tmp_path: Path,
    levels: object,
) -> None:
    data = {"levels": levels}
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert len(config.levels) == 10
    assert config.levels[0] == LevelConfig(19, 19, 42)
    assert config.levels[1] == LevelConfig(19, 19, 0)


def test_unreadable_file_raises_value_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    config_file = create_config_file(tmp_path, "{}")

    def fail_open(*args: object, **kwargs: object) -> None:
        raise PermissionError("Permission denied")

    monkeypatch.setattr("builtins.open", fail_open)

    with pytest.raises(ValueError, match="Unable to read configuration file"):
        load_config(config_file)


def test_more_than_ten_levels_are_preserved(tmp_path: Path) -> None:
    data = {
        "levels": [
            {"width": 19, "height": 19, "seed": 42},
            *[{"width": 21, "height": 21, "seed": i} for i in range(1, 12)],
        ]
    }
    config_file = create_config_file(tmp_path, json.dumps(data))

    config = load_config(config_file)

    assert len(config.levels) == 12
    assert config.levels[11] == LevelConfig(21, 21, 11)
