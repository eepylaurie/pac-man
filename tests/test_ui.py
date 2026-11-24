import pygame
import pytest

from collections.abc import Generator
from pathlib import Path
from types import SimpleNamespace
from typing import cast
from unittest.mock import MagicMock

from src.config import GameConfig
from src.entities import Ghost
from src.game_state import GameSession
from src.highscore import HighscoreManager, MAX_NAME_LENGTH
from src.ui import (
    PacManApp,
    COLOR_BG,
    COLOR_EDIBLE_GHOST,
    COLOR_PACMAN,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)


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


def test_render_fills_screen_with_background_color(
    app: PacManApp,
) -> None:
    app._render_main_menu()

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

    app._render_main_menu()

    assert "Pac-Man" in drawn_text
    assert "> Start Game" in drawn_text
    assert "  View Highscores" in drawn_text
    assert "  Instructions" in drawn_text
    assert "  Exit" in drawn_text
    assert "highscores:" in drawn_text
    assert "No highscores recorded yet" in drawn_text


def test_render_highscores_screen_without_scores(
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
    app.state = "HIGHSCORES"

    app._render_highscores_screen()

    assert "TOP 10 HIGHSCORES" in drawn_text
    assert "No scores saved yet. Play a game to set a record!" in drawn_text
    assert "Press ESC or ENTER to return to Main Menu" in drawn_text


def test_render_highscores_screen_with_scores(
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

    app.highscores.add_score("Laurie", 500)
    app.highscores.add_score("Sara", 300)

    monkeypatch.setattr(app, "_draw_centered_text", capture_text)
    app.state = "HIGHSCORES"

    app._render_highscores_screen()

    assert "TOP 10 HIGHSCORES" in drawn_text
    assert "1. Laurie - 500 pts" in drawn_text
    assert "2. Sara - 300 pts" in drawn_text
    assert (
        "No scores saved yet. Play a game to set a record!" not in drawn_text
    )
    assert "Press ESC or ENTER to return to Main Menu" in drawn_text


def test_render_instructions_screen_displays_all_content(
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
    app.state = "INSTRUCTIONS"

    app._render_instructions_screen()

    assert drawn_text == [
        "INSTRUCTIONS & CONTROLS",
        "GAME RULES:",
        "Eat all pacgums and super-pacgums in the maze to advance.",
        "Complete all 10 levels without losing all lives to win!",
        "Super-pacgums in the 4 corners make ghosts edible briefly.",
        "CONTROLS:",
        "Move Player: Arrow Keys or W / A / S / D",
        "Pause / Resume Game: P or ESC",
        "REVIEW CHEAT MODE KEYS (In-Game):",
        "I : Toggle Invincibility (ghost collisions)",
        "K : Skip Current Level immediately",
        "F : Toggle Freeze Ghosts",
        "L : Add +1 Extra Life",
        "M : Toggle Fast Player Speed",
        "E : Make All Ghosts Edible now",
        "Press ESC or ENTER to return to Main Menu",
    ]


def test_render_gameplay_without_session(app: PacManApp) -> None:
    app.state = "PLAYING"
    app.session = None

    app._render_gameplay()

    assert app.screen.get_at((0, 0))[:3] == (14, 15, 22)


def test_render_gameplay_draws_maze_elements(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    maze = SimpleNamespace(
        width=2,
        height=2,
        grid=[[0, 0], [0, 0]],
        pacgums=[(1, 0)],
        super_pacgums=[(1, 1)],
        is_solid_block=lambda x, y: (x, y) == (0, 0),
    )
    app.session = cast(
        GameSession,
        SimpleNamespace(
            maze=maze,
            player=SimpleNamespace(
                x=0,
                y=0,
                direction=(0, 0),
                lives=3,
            ),
            ghosts=[],
            current_level_index=0,
            total_levels=3,
            level_time_left=60.0,
            score=0,
            active_cheats_summary=lambda: "None",
        ),
    )

    drawn_rects: list[tuple[object, ...]] = []
    drawn_circles: list[tuple[object, ...]] = []

    def capture_rect(*args: object, **kwargs: object) -> None:
        drawn_rects.append(args)

    def capture_circle(*args: object, **kwargs: object) -> None:
        drawn_circles.append(args)

    monkeypatch.setattr(pygame.draw, "rect", capture_rect)
    monkeypatch.setattr(pygame.draw, "circle", capture_circle)

    app.state = "PLAYING"
    app._render_gameplay()

    assert len(drawn_rects) == 3
    assert len(drawn_circles) == 3
    assert drawn_circles[2][1] == COLOR_PACMAN
    assert drawn_circles[0][1] == (240, 230, 195)
    assert drawn_circles[1][1] == (255, 230, 60)


def test_draw_player_without_session(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_circles: list[tuple[object, ...]] = []

    def capture_circle(*args: object, **kwargs: object) -> None:
        drawn_circles.append(args)

    monkeypatch.setattr(pygame.draw, "circle", capture_circle)

    app.session = None
    app._draw_player(0, 0, 30)

    assert drawn_circles == []


def test_draw_player_draws_pacman(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_circles: list[tuple[object, ...]] = []
    drawn_polygons: list[tuple[object, ...]] = []

    def capture_circle(*args: object, **kwargs: object) -> None:
        drawn_circles.append(args)

    def capture_polygon(*args: object, **kwargs: object) -> None:
        drawn_polygons.append(args)

    monkeypatch.setattr(pygame.draw, "circle", capture_circle)
    monkeypatch.setattr(pygame.draw, "polygon", capture_polygon)

    app.session = cast(
        GameSession,
        SimpleNamespace(
            player=SimpleNamespace(
                x=2,
                y=3,
                direction=(1, 0),
            ),
        ),
    )

    app._draw_player(10, 20, 30)

    assert len(drawn_circles) == 1
    assert drawn_circles[0][1] == COLOR_PACMAN
    assert drawn_circles[0][2] == (85, 125)
    assert len(drawn_polygons) == 1
    assert drawn_polygons[0][1] == COLOR_BG


def test_draw_ghost_normal_state(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_circles: list[tuple[object, ...]] = []
    drawn_rects: list[tuple[object, ...]] = []

    def capture_circle(*args: object, **kwargs: object) -> None:
        drawn_circles.append(args)

    def capture_rect(*args: object, **kwargs: object) -> None:
        drawn_rects.append(args)

    monkeypatch.setattr(pygame.draw, "circle", capture_circle)
    monkeypatch.setattr(pygame.draw, "rect", capture_rect)

    ghost = cast(
        Ghost,
        SimpleNamespace(
            x=2,
            y=3,
            color=(255, 0, 0),
            is_waiting_respawn=False,
            is_edible=False,
            edible_timer=0.0,
        ),
    )

    app._draw_ghost(ghost, 10, 20, 30)

    assert len(drawn_circles) == 5
    assert drawn_circles[0][1] == (255, 0, 0)
    assert len(drawn_rects) == 1


def test_draw_ghost_edible_state(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_circles: list[tuple[object, ...]] = []

    def capture_circle(*args: object, **kwargs: object) -> None:
        drawn_circles.append(args)

    monkeypatch.setattr(pygame.draw, "circle", capture_circle)
    monkeypatch.setattr(
        pygame.draw,
        "rect",
        lambda *args, **kwargs: None,
    )

    ghost = cast(
        Ghost,
        SimpleNamespace(
            x=0,
            y=0,
            color=(255, 0, 0),
            is_waiting_respawn=False,
            is_edible=True,
            edible_timer=5.0,
        ),
    )

    app._draw_ghost(ghost, 0, 0, 30)

    assert drawn_circles[0][1] == COLOR_EDIBLE_GHOST


def test_draw_ghost_respawning_state(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_circles: list[tuple[object, ...]] = []

    def capture_circle(*args: object, **kwargs: object) -> None:
        drawn_circles.append(args)

    monkeypatch.setattr(pygame.draw, "circle", capture_circle)

    ghost = cast(
        Ghost,
        SimpleNamespace(
            x=1,
            y=2,
            color=(255, 0, 0),
            is_waiting_respawn=True,
            is_edible=False,
            edible_timer=0.0,
        ),
    )

    app._draw_ghost(ghost, 10, 20, 30)

    assert len(drawn_circles) == 1
    assert drawn_circles[0][1] == (255, 0, 0)
    assert drawn_circles[0][2] == (55, 95)
    assert drawn_circles[0][3] == 5


def test_draw_hud_without_session(
    app: PacManApp,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    drawn_rects: list[tuple[object, ...]] = []

    def capture_rect(*args: object, **kwargs: object) -> None:
        drawn_rects.append(args)

    monkeypatch.setattr(pygame.draw, "rect", capture_rect)

    app.session = None
    app._draw_hud()

    assert drawn_rects == []


def test_draw_hud_displays_game_information(
    app: PacManApp,
) -> None:
    rendered_text: list[str] = []

    fake_font_medium = MagicMock()
    fake_font_small = MagicMock()

    def capture_render(
        text: str,
        antialias: bool,
        color: tuple[int, int, int],
    ) -> pygame.Surface:
        rendered_text.append(text)
        return pygame.Surface((1, 1))

    fake_font_medium.render.side_effect = capture_render
    fake_font_small.render.side_effect = capture_render

    app.font_medium = cast(pygame.font.Font, fake_font_medium)
    app.font_small = cast(pygame.font.Font, fake_font_small)

    app.session = cast(
        GameSession,
        SimpleNamespace(
            current_level_index=1,
            total_levels=3,
            level_time_left=59.8,
            score=500,
            player=SimpleNamespace(lives=2),
            active_cheats_summary=lambda: "Invincibility",
        ),
    )

    app._draw_hud()

    assert rendered_text[0] == (
        "Score: 500     Lives: 2     Level: 2/3     Time: 60s"
    )
    assert "Invincibility" in rendered_text[1]
    assert "[P/ESC]: Pause" in rendered_text[1]


def test_render_game_over_screen(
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
    app.session = cast(GameSession, SimpleNamespace(score=500))

    app._render_end_screen(is_victory=False)

    assert "GAME OVER" in drawn_text
    assert "Final Score: 500 pts" in drawn_text


def test_render_victory_screen(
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
    app.session = cast(GameSession, SimpleNamespace(score=1500))

    app._render_end_screen(is_victory=True)

    assert "VICTORY!" in drawn_text
    assert "Congratulations! You completed all levels!" in drawn_text
    assert "Final Score: 1500 pts" in drawn_text


def test_end_screen_enter_saves_score_and_returns_to_menu(
    app: PacManApp,
) -> None:
    app.session = cast(GameSession, SimpleNamespace(score=500))
    app.name_input = "Laurie"

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)

    app._handle_end_input(event)

    scores = app.highscores.get_top_scores()

    assert any(
        entry.name == "Laurie" and entry.score == 500 for entry in scores
    )
    assert app.session is None
    assert app.state == "MENU"


def test_end_screen_empty_name_uses_player_fallback(
    app: PacManApp,
) -> None:
    app.session = cast(GameSession, SimpleNamespace(score=300))
    app.name_input = ""

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)

    app._handle_end_input(event)

    scores = app.highscores.get_top_scores()

    assert any(
        entry.name == "Player" and entry.score == 300 for entry in scores
    )
    assert app.session is None
    assert app.state == "MENU"


def test_end_screen_backspace_removes_last_character(
    app: PacManApp,
) -> None:
    app.name_input = "Laurie"

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_BACKSPACE)

    app._handle_end_input(event)

    assert app.name_input == "Lauri"


def test_end_screen_accepts_only_ascii_letters_digits_and_spaces(
    app: PacManApp,
) -> None:
    valid_event = pygame.event.Event(
        pygame.KEYDOWN, key=pygame.K_a, unicode="a"
    )
    app._handle_end_input(valid_event)

    digit_event = pygame.event.Event(
        pygame.KEYDOWN, key=pygame.K_5, unicode="5"
    )
    app._handle_end_input(digit_event)

    space_event = pygame.event.Event(
        pygame.KEYDOWN, key=pygame.K_SPACE, unicode=" "
    )
    app._handle_end_input(space_event)

    punctuation_event = pygame.event.Event(
        pygame.KEYDOWN, key=pygame.K_EXCLAIM, unicode="!"
    )
    app._handle_end_input(punctuation_event)

    non_ascii_event = pygame.event.Event(
        pygame.KEYDOWN, key=pygame.K_e, unicode="é"
    )
    app._handle_end_input(non_ascii_event)

    assert app.name_input == "a5 "


def test_end_screen_name_does_not_exceed_max_length(
    app: PacManApp,
) -> None:
    app.name_input = "A" * MAX_NAME_LENGTH

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_b, unicode="b")

    app._handle_end_input(event)

    assert len(app.name_input) == MAX_NAME_LENGTH
    assert app.name_input == "A" * MAX_NAME_LENGTH
