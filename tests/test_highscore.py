import pytest

from src.highscore import validate_player_name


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
