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
