import pygame
import pytest

from collections.abc import Generator
from pathlib import Path

from src.config import GameConfig
from src.highscore import HighscoreManager
from src.ui import PacManApp, WINDOW_HEIGHT, WINDOW_WIDTH


@pytest.fixture
def app(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> Generator[PacManApp, None, None]:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    pygame.display.init()

    config = GameConfig()
    highscores = HighscoreManager(tmp_path / "highscores.json")

    application = PacManApp(config, highscores)

    yield application

    pygame.quit()


def test_app_initializes_with_default_state(app: PacManApp) -> None:
    assert app.state == "MENU"
    assert app.running is True
    assert app.anim_timer == 0.0


def test_app_creates_window_with_expected_dimensions(
    app: PacManApp,
) -> None:
    assert app.screen.get_size() == (WINDOW_WIDTH, WINDOW_HEIGHT)


def test_app_sets_window_caption(app: PacManApp) -> None:
    assert pygame.display.get_caption()[0] == "Pac-Man - 42"


def test_quit_event_stops_application(app: PacManApp) -> None:
    pygame.event.post(pygame.event.Event(pygame.QUIT))

    app._handle_events()

    assert app.running is False


def test_render_fills_screen_with_background_color(
    app: PacManApp,
) -> None:
    app._render()

    assert app.screen.get_at((0, 0))[:3] == (14, 15, 22)


def test_app_initializes_main_menu_options(app: PacManApp) -> None:
    assert app.menu_index == 0
    assert app.menu_items == [
        "Start Game",
        "View Highscores",
        "Instructions",
        "Exit",
    ]


def test_render_displays_main_menu_content(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_text: list[str] = []

    def capture_text(
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        y: int,
    ) -> None:
        drawn_text.append(text)

    monkeypatch.setattr(app, "_draw_centered_text", capture_text)

    app._render()

    assert "Pac-Man" in drawn_text
    assert "> Start Game" in drawn_text
    assert "  View Highscores" in drawn_text
    assert "  Instructions" in drawn_text
    assert "  Exit" in drawn_text
    assert "highscores:" in drawn_text
    assert "No highscores recorded yet" in drawn_text
