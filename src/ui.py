"""Pygame graphical user interface for the Pac-Man game."""

import pygame

from src.config import GameConfig
from src.highscore import HighscoreManager


WINDOW_WIDTH: int = 860
WINDOW_HEIGHT: int = 860
FPS: int = 60

COLOR_BG: tuple[int, int, int] = (14, 15, 22)
COLOR_TEXT: tuple[int, int, int] = (240, 240, 245)
COLOR_HIGHLIGHT: tuple[int, int, int] = (255, 225, 35)
COLOR_MUTED: tuple[int, int, int] = (155, 165, 185)


class PacManApp:
    """Main graphical application for Pac-Man."""

    def __init__(
        self,
        config: GameConfig,
        highscores: HighscoreManager,
    ) -> None:
        """Initialize Pygame and the application state.

        Args:
            config: Validated game configuration.
            highscores: Persistent highscore manager.
        """
        self.config: GameConfig = config
        self.highscores: HighscoreManager = highscores

        self.state: str = "MENU"
        self.menu_index: int = 0
        self.menu_items: list[str] = [
            "Start Game",
            "View Highscores",
            "Instructions",
            "Exit",
        ]
        self.running: bool = True
        self.anim_timer: float = 0.0

        pygame.init()

        pygame.display.set_caption("Pac-Man - 42")
        self.screen: pygame.Surface = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )

        self.clock: pygame.time.Clock = pygame.time.Clock()

        self.font_title: pygame.font.Font = pygame.font.SysFont(
            "arial", 54, bold=True
        )
        self.font_large: pygame.font.Font = pygame.font.SysFont(
            "arial", 30, bold=True
        )
        self.font_medium: pygame.font.Font = pygame.font.SysFont(
            "arial", 22, bold=True
        )
        self.font_small: pygame.font.Font = pygame.font.SysFont("arial", 18)

    def run(self) -> None:
        """Run the main application loop."""
        try:
            while self.running:
                delta_time = self.clock.tick(FPS) / 1000.0
                self.anim_timer += delta_time

                self._handle_events()
                self._render()

        finally:
            pygame.quit()

    def _handle_events(self) -> None:
        """Handle application-level Pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def _render(self) -> None:
        """Render the current application screen."""
        if self.state == "MENU":
            self._render_main_menu()
        elif self.state == "HIGHSCORES":
            self._render_highscores_screen()
        else:
            self.screen.fill(COLOR_BG)

        pygame.display.flip()

    def _draw_centered_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        y: int,
    ) -> None:
        """Render a horizontally centered text line at vertical position y."""
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(WINDOW_WIDTH // 2, y))
        self.screen.blit(surface, rect)

    def _render_main_menu(self) -> None:
        """Draw the Main Menu with options and highscore preview."""
        self.screen.fill(COLOR_BG)

        self._draw_centered_text(
            "Pac-Man", self.font_title, COLOR_HIGHLIGHT, 100
        )
        self._draw_centered_text(
            "Push SPACE or ENTER to play",
            self.font_medium,
            COLOR_TEXT,
            165,
        )

        start_y = 240
        for idx, label in enumerate(self.menu_items):
            is_selected = idx == self.menu_index
            prefix = "> " if is_selected else "  "
            color = COLOR_HIGHLIGHT if is_selected else COLOR_TEXT

            self._draw_centered_text(
                f"{prefix}{label}",
                self.font_large,
                color,
                start_y + idx * 48,
            )

        self._draw_centered_text(
            "highscores:", self.font_medium, COLOR_TEXT, 470
        )

        scores = self.highscores.get_top_scores()

        if not scores:
            self._draw_centered_text(
                "No highscores recorded yet",
                self.font_small,
                COLOR_MUTED,
                510,
            )
        else:
            for idx, entry in enumerate(scores[:10]):
                self._draw_centered_text(
                    f"{idx + 1}. {entry.name} - {entry.score} pts",
                    self.font_small,
                    COLOR_TEXT,
                    508 + idx * 28,
                )

    def _render_highscores_screen(self) -> None:
        """Draw the dedicated Top 10 Highscores screen."""
        self.screen.fill(COLOR_BG)
        self._draw_centered_text(
            "TOP 10 HIGHSCORES", self.font_title, COLOR_HIGHLIGHT, 100
        )
        scores = self.highscores.get_top_scores()

        if not scores:
            self._draw_centered_text(
                "No scores saved yet. Play a game to set a record!",
                self.font_medium,
                COLOR_MUTED,
                320,
            )
        else:
            for idx, entry in enumerate(scores[:10]):
                self._draw_centered_text(
                    f"{idx + 1}. {entry.name} - {entry.score} pts",
                    self.font_large,
                    COLOR_TEXT,
                    190 + idx * 45,
                )

        self._draw_centered_text(
            "Press ESC or ENTER to return to Main Menu",
            self.font_medium,
            COLOR_MUTED,
            780,
        )
