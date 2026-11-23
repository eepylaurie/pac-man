"""Pygame graphical user interface for the Pac-Man game."""

import pygame

from src.config import GameConfig
from src.highscore import HighscoreManager


WINDOW_WIDTH: int = 860
WINDOW_HEIGHT: int = 860
FPS: int = 60

COLOR_BG: tuple[int, int, int] = (14, 15, 22)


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
        """Render the current application frame."""
        self.screen.fill(COLOR_BG)
        pygame.display.flip()
