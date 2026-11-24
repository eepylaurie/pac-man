"""Pygame graphical user interface for the Pac-Man game."""

import math
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="pygame")
import pygame  # noqa: E402

from src.config import GameConfig  # noqa: E402
from src.entities import Ghost  # noqa: E402
from src.game_state import GameSession  # noqa: E402
from src.highscore import HighscoreManager, MAX_NAME_LENGTH  # noqa: E402
from src.maze_adapter import (  # noqa: E402
    WALL_EAST,
    WALL_NORTH,
    WALL_SOUTH,
    WALL_WEST,
)


WINDOW_WIDTH: int = 860
WINDOW_HEIGHT: int = 860
HUD_HEIGHT: int = 70
FPS: int = 60

COLOR_BG: tuple[int, int, int] = (14, 15, 22)
COLOR_BLOCK_42: tuple[int, int, int] = (38, 88, 208)
COLOR_BLOCK_BORDER: tuple[int, int, int] = (80, 130, 245)
COLOR_WALL: tuple[int, int, int] = (175, 195, 235)
COLOR_PACGUM: tuple[int, int, int] = (240, 230, 195)
COLOR_SUPER_PACGUM: tuple[int, int, int] = (255, 230, 60)
COLOR_PACMAN: tuple[int, int, int] = (255, 215, 0)
COLOR_EDIBLE_GHOST: tuple[int, int, int] = (45, 110, 255)
COLOR_EDIBLE_FLASH: tuple[int, int, int] = (235, 240, 255)
COLOR_TEXT: tuple[int, int, int] = (240, 240, 245)
COLOR_HIGHLIGHT: tuple[int, int, int] = (255, 225, 35)
COLOR_MUTED: tuple[int, int, int] = (155, 165, 185)
COLOR_DANGER: tuple[int, int, int] = (255, 85, 85)
COLOR_SUCCESS: tuple[int, int, int] = (85, 240, 140)


class PacManApp:
    """Main graphical application managing menus, gameplay view, and HUD."""

    def __init__(
        self,
        config: GameConfig,
        highscores: HighscoreManager,
    ) -> None:
        """Initialize the Pygame window, fonts, and application state.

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
        self.pause_index: int = 0
        self.pause_items: list[str] = [
            "Resume the game",
            "Return to the main menu",
        ]
        self.name_input: str = ""
        self.session: GameSession | None = None
        self.anim_timer: float = 0.0
        self.running: bool = True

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
        self.font_small: pygame.font.Font = pygame.font.SysFont(
            "arial", 18, bold=False
        )

    def start_new_game(self) -> None:
        """Create a fresh GameSession and switch to the gameplay screen."""
        self.session = GameSession(self.config)
        self.name_input = ""
        self.pause_index = 0
        self.state = "PLAYING"

    def run(self) -> None:
        """Execute the main Pygame event and rendering loop."""
        try:
            while self.running:
                dt = self.clock.tick(FPS) / 1000.0
                self.anim_timer += dt
                self._handle_events()

                if self.state == "PLAYING" and self.session is not None:
                    self.session.update(dt)
                    if self.session.is_game_over:
                        self.name_input = ""
                        self.state = "GAME_OVER"
                    elif self.session.is_victory:
                        self.name_input = ""
                        self.state = "VICTORY"

                self._render()
                pygame.display.flip()
        finally:
            pygame.quit()

    def _handle_events(self) -> None:
        """Process Pygame window and keyboard input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            if event.type != pygame.KEYDOWN:
                continue

            if self.state == "MENU":
                self._handle_menu_input(event.key)
            elif self.state in ("HIGHSCORES", "INSTRUCTIONS"):
                if event.key in (
                    pygame.K_ESCAPE,
                    pygame.K_RETURN,
                    pygame.K_SPACE,
                ):
                    self.state = "MENU"
            elif self.state == "PLAYING":
                self._handle_playing_input(event.key)
            elif self.state == "PAUSED":
                self._handle_pause_input(event.key)
            elif self.state in ("GAME_OVER", "VICTORY"):
                self._handle_end_input(event)

    def _handle_menu_input(self, key: int) -> None:
        """Handle navigation and selection on the Main Menu."""
        if key in (pygame.K_UP, pygame.K_w):
            self.menu_index = (self.menu_index - 1) % len(self.menu_items)
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.menu_index = (self.menu_index + 1) % len(self.menu_items)
        elif key == pygame.K_SPACE:
            self.start_new_game()
        elif key == pygame.K_RETURN:
            choice = self.menu_items[self.menu_index]
            if choice == "Start Game":
                self.start_new_game()
            elif choice == "View Highscores":
                self.state = "HIGHSCORES"
            elif choice == "Instructions":
                self.state = "INSTRUCTIONS"
            elif choice == "Exit":
                self.running = False
        elif key == pygame.K_ESCAPE:
            self.running = False

    def _handle_playing_input(self, key: int) -> None:
        """Handle movement, pause, and cheat mode keys during gameplay."""
        if self.session is None:
            return

        if key in (pygame.K_p, pygame.K_ESCAPE):
            self.session.is_paused = True
            self.pause_index = 0
            self.state = "PAUSED"
            return

        if key in (pygame.K_UP, pygame.K_w, pygame.K_z):
            self.session.player.set_desired_direction(0, -1)
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.session.player.set_desired_direction(0, 1)
        elif key in (pygame.K_LEFT, pygame.K_a, pygame.K_q):
            self.session.player.set_desired_direction(-1, 0)
        elif key in (pygame.K_RIGHT, pygame.K_d):
            self.session.player.set_desired_direction(1, 0)
        elif key == pygame.K_i:
            self.session.toggle_invincibility()
        elif key in (pygame.K_k, pygame.K_n):
            self.session.skip_level()
        elif key == pygame.K_f:
            self.session.toggle_ghost_freeze()
        elif key == pygame.K_l:
            self.session.add_extra_life()
        elif key == pygame.K_m:
            self.session.toggle_speed_boost()
        elif key == pygame.K_e:
            self.session.make_all_ghosts_edible()

    def _handle_pause_input(self, key: int) -> None:
        """Handle navigation on the Pause Menu."""
        if self.session is None:
            self.state = "MENU"
            return

        if key in (pygame.K_UP, pygame.K_w):
            self.pause_index = (self.pause_index - 1) % len(self.pause_items)
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.pause_index = (self.pause_index + 1) % len(self.pause_items)
        elif key in (pygame.K_p, pygame.K_ESCAPE):
            self.session.is_paused = False
            self.state = "PLAYING"
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            if self.pause_index == 0:
                self.session.is_paused = False
                self.state = "PLAYING"
            else:
                self.session = None
                self.state = "MENU"

    def _handle_end_input(self, event: pygame.event.Event) -> None:
        """Handle player name input on Game Over and Victory screens."""
        if event.key == pygame.K_RETURN:
            final_score = self.session.score if self.session else 0
            raw = self.name_input.strip()
            entered_name = raw if raw else "Player"
            try:
                self.highscores.add_score(entered_name, final_score)
            except ValueError:
                self.highscores.add_score("Player", final_score)
            self.session = None
            self.state = "MENU"
        elif event.key == pygame.K_BACKSPACE:
            self.name_input = self.name_input[:-1]
        else:
            ch = event.unicode
            if (
                ch
                and ch.isascii()
                and (ch.isalnum() or ch == " ")
                and len(self.name_input) < MAX_NAME_LENGTH
            ):
                self.name_input += ch

    def _render(self) -> None:
        """Dispatch rendering according to the active screen state."""
        if self.state == "MENU":
            self._render_main_menu()
        elif self.state == "HIGHSCORES":
            self._render_highscores_screen()
        elif self.state == "INSTRUCTIONS":
            self._render_instructions_screen()
        elif self.state == "PLAYING":
            self._render_gameplay()
        elif self.state == "PAUSED":
            self._render_gameplay()
            self._render_pause_overlay()
        elif self.state == "GAME_OVER":
            self._render_end_screen(is_victory=False)
        elif self.state == "VICTORY":
            self._render_end_screen(is_victory=True)

    def _draw_centered_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        y: int,
    ) -> None:
        """Render a horizontally centered text line at vertical position y.

        Args:
            text: String to render.
            font: Pygame font instance.
            color: RGB tuple.
            y: Vertical center coordinate in pixels.
        """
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

    def _render_instructions_screen(self) -> None:
        """Draw the Instructions screen with rules, controls, and cheats."""
        self.screen.fill(COLOR_BG)
        self._draw_centered_text(
            "INSTRUCTIONS & CONTROLS", self.font_title, COLOR_HIGHLIGHT, 85
        )
        lines: list[tuple[str, tuple[int, int, int]]] = [
            ("GAME RULES:", COLOR_HIGHLIGHT),
            (
                "Eat all pacgums and super-pacgums in the maze to advance.",
                COLOR_TEXT,
            ),
            (
                "Complete all 10 levels without losing all lives to win!",
                COLOR_TEXT,
            ),
            (
                "Super-pacgums in the 4 corners make ghosts edible briefly.",
                COLOR_TEXT,
            ),
            ("", COLOR_TEXT),
            ("CONTROLS:", COLOR_HIGHLIGHT),
            ("Move Player: Arrow Keys or W / A / S / D", COLOR_TEXT),
            ("Pause / Resume Game: P or ESC", COLOR_TEXT),
            ("", COLOR_TEXT),
            ("REVIEW CHEAT MODE KEYS (In-Game):", COLOR_HIGHLIGHT),
            ("I : Toggle Invincibility (no life lost)", COLOR_TEXT),
            ("K : Skip Current Level immediately", COLOR_TEXT),
            ("F : Toggle Freeze Ghosts", COLOR_TEXT),
            ("L : Add +1 Extra Life", COLOR_TEXT),
            ("M : Toggle Fast Player Speed", COLOR_TEXT),
            ("E : Make All Ghosts Edible now", COLOR_TEXT),
        ]
        for idx, (line, col) in enumerate(lines):
            if line:
                self._draw_centered_text(
                    line, self.font_medium, col, 160 + idx * 34
                )
        self._draw_centered_text(
            "Press ESC or ENTER to return to Main Menu",
            self.font_medium,
            COLOR_MUTED,
            790,
        )

    def _render_pause_overlay(self) -> None:
        """Draw the semi-transparent Pause Menu over the ongoing game."""
        overlay = pygame.Surface(
            (WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA
        )
        overlay.fill((0, 0, 0, 185))
        self.screen.blit(overlay, (0, 0))

        self._draw_centered_text(
            "GAME PAUSED", self.font_title, COLOR_HIGHLIGHT, 280
        )
        for idx, label in enumerate(self.pause_items):
            selected = idx == self.pause_index
            prefix = "> " if selected else "  "
            color = COLOR_HIGHLIGHT if selected else COLOR_TEXT
            self._draw_centered_text(
                f"{prefix}{label}",
                self.font_large,
                color,
                390 + idx * 58,
            )

    def _render_end_screen(self, is_victory: bool) -> None:
        """Render the Game Over or Victory screen with player name input."""
        self.screen.fill(COLOR_BG)
        final_score = self.session.score if self.session else 0

        if is_victory:
            self._draw_centered_text(
                "VICTORY!", self.font_title, COLOR_SUCCESS, 180
            )
            self._draw_centered_text(
                "Congratulations! You completed all levels!",
                self.font_large,
                COLOR_HIGHLIGHT,
                255,
            )
        else:
            self._draw_centered_text(
                "GAME OVER", self.font_title, COLOR_DANGER, 200
            )

        self._draw_centered_text(
            f"Final Score: {final_score} pts",
            self.font_large,
            COLOR_TEXT,
            340,
        )
        self._draw_centered_text(
            "Enter your name for the highscore list (max 10 chars):",
            self.font_medium,
            COLOR_MUTED,
            430,
        )

        box_rect = pygame.Rect(WINDOW_WIDTH // 2 - 180, 465, 360, 56)
        pygame.draw.rect(
            self.screen, (30, 35, 52), box_rect, border_radius=6
        )
        pygame.draw.rect(
            self.screen,
            COLOR_HIGHLIGHT,
            box_rect,
            width=2,
            border_radius=6,
        )

        cursor = "_" if int(self.anim_timer * 3) % 2 == 0 else " "
        self._draw_centered_text(
            f"{self.name_input}{cursor}",
            self.font_large,
            COLOR_TEXT,
            493,
        )
        self._draw_centered_text(
            "Press ENTER to save score and return to Main Menu",
            self.font_medium,
            COLOR_MUTED,
            585,
        )

    def _render_gameplay(self) -> None:
        """Render the maze, items, player, ghosts, and bottom/top HUD."""
        self.screen.fill(COLOR_BG)
        if self.session is None:
            return

        maze = self.session.maze
        avail_w = WINDOW_WIDTH - 40
        avail_h = WINDOW_HEIGHT - HUD_HEIGHT - 30
        cell_size = max(12, min(avail_w // maze.width, avail_h // maze.height))
        board_w = cell_size * maze.width
        board_h = cell_size * maze.height
        offset_x = (WINDOW_WIDTH - board_w) // 2
        offset_y = (WINDOW_HEIGHT - HUD_HEIGHT - board_h) // 2

        for y in range(maze.height):
            for x in range(maze.width):
                px = offset_x + x * cell_size
                py = offset_y + y * cell_size
                rect = pygame.Rect(px, py, cell_size, cell_size)

                if maze.is_solid_block(x, y):
                    pygame.draw.rect(
                        self.screen,
                        COLOR_BLOCK_42,
                        rect.inflate(-2, -2),
                        border_radius=3,
                    )
                    pygame.draw.rect(
                        self.screen,
                        COLOR_BLOCK_BORDER,
                        rect.inflate(-2, -2),
                        width=1,
                        border_radius=3,
                    )
                    continue

                mask = maze.grid[y][x]
                if mask & WALL_NORTH:
                    pygame.draw.line(
                        self.screen,
                        COLOR_WALL,
                        (px, py),
                        (px + cell_size, py),
                        2,
                    )
                if mask & WALL_EAST:
                    pygame.draw.line(
                        self.screen,
                        COLOR_WALL,
                        (px + cell_size, py),
                        (px + cell_size, py + cell_size),
                        2,
                    )
                if mask & WALL_SOUTH:
                    pygame.draw.line(
                        self.screen,
                        COLOR_WALL,
                        (px, py + cell_size),
                        (px + cell_size, py + cell_size),
                        2,
                    )
                if mask & WALL_WEST:
                    pygame.draw.line(
                        self.screen,
                        COLOR_WALL,
                        (px, py),
                        (px, py + cell_size),
                        2,
                    )

        for gx, gy in maze.pacgums:
            cx = offset_x + gx * cell_size + cell_size // 2
            cy = offset_y + gy * cell_size + cell_size // 2
            pygame.draw.circle(
                self.screen, COLOR_PACGUM, (cx, cy), max(2, cell_size // 10)
            )

        pulse = int(2 * math.sin(self.anim_timer * 6.0))
        for sx, sy in maze.super_pacgums:
            cx = offset_x + sx * cell_size + cell_size // 2
            cy = offset_y + sy * cell_size + cell_size // 2
            radius = max(5, cell_size // 4 + pulse)
            pygame.draw.circle(
                self.screen, COLOR_SUPER_PACGUM, (cx, cy), radius
            )

        self._draw_player(offset_x, offset_y, cell_size)
        for ghost in self.session.ghosts:
            self._draw_ghost(ghost, offset_x, offset_y, cell_size)

        self._draw_hud()

    def _draw_player(
        self, offset_x: int, offset_y: int, cell_size: int
    ) -> None:
        """Draw Pac-Man with an animated mouth facing movement direction."""
        if self.session is None:
            return
        player = self.session.player
        cx = offset_x + player.x * cell_size + cell_size // 2
        cy = offset_y + player.y * cell_size + cell_size // 2
        radius = max(6, int(cell_size * 0.38))

        pygame.draw.circle(self.screen, COLOR_PACMAN, (cx, cy), radius)
        dx, dy = player.direction
        if (dx, dy) == (0, 0):
            dx, dy = (1, 0)

        mouth_open = abs(math.sin(self.anim_timer * 10.0)) * 0.45
        base_angle = math.atan2(dy, dx)
        p1 = (cx, cy)
        p2 = (
            int(cx + radius * 1.2 * math.cos(base_angle - mouth_open)),
            int(cy + radius * 1.2 * math.sin(base_angle - mouth_open)),
        )
        p3 = (
            int(cx + radius * 1.2 * math.cos(base_angle + mouth_open)),
            int(cy + radius * 1.2 * math.sin(base_angle + mouth_open)),
        )
        pygame.draw.polygon(self.screen, COLOR_BG, [p1, p2, p3])

    def _draw_ghost(
        self,
        ghost: Ghost,
        offset_x: int,
        offset_y: int,
        cell_size: int,
    ) -> None:
        """Draw a ghost in normal, edible, or respawning state."""
        cx = offset_x + ghost.x * cell_size + cell_size // 2
        cy = offset_y + ghost.y * cell_size + cell_size // 2
        radius = max(6, int(cell_size * 0.36))

        if ghost.is_waiting_respawn:
            pygame.draw.circle(
                self.screen, ghost.color, (cx, cy), radius // 2, width=2
            )
            return

        color = ghost.color
        if ghost.is_edible:
            if ghost.edible_timer < 2.0 and int(self.anim_timer * 8) % 2 == 0:
                color = COLOR_EDIBLE_FLASH
            else:
                color = COLOR_EDIBLE_GHOST

        pygame.draw.circle(self.screen, color, (cx, cy - radius // 5), radius)
        body_rect = pygame.Rect(
            cx - radius, cy - radius // 5, radius * 2, radius
        )
        pygame.draw.rect(self.screen, color, body_rect)

        eye_r = max(2, radius // 4)
        pygame.draw.circle(
            self.screen,
            (255, 255, 255),
            (cx - radius // 3, cy - radius // 4),
            eye_r,
        )
        pygame.draw.circle(
            self.screen,
            (255, 255, 255),
            (cx + radius // 3, cy - radius // 4),
            eye_r,
        )
        pygame.draw.circle(
            self.screen,
            (20, 30, 90),
            (cx - radius // 3, cy - radius // 4),
            max(1, eye_r // 2),
        )
        pygame.draw.circle(
            self.screen,
            (20, 30, 90),
            (cx + radius // 3, cy - radius // 4),
            max(1, eye_r // 2),
        )

    def _draw_hud(self) -> None:
        """Draw the always-visible In-Game HUD bar at the bottom."""
        if self.session is None:
            return

        hud_y = WINDOW_HEIGHT - HUD_HEIGHT
        pygame.draw.rect(
            self.screen,
            (22, 25, 38),
            pygame.Rect(0, hud_y, WINDOW_WIDTH, HUD_HEIGHT),
        )
        pygame.draw.line(
            self.screen,
            COLOR_WALL,
            (0, hud_y),
            (WINDOW_WIDTH, hud_y),
            2,
        )

        lvl_num = self.session.current_level_index + 1
        total_lvls = self.session.total_levels
        time_left = max(0, int(math.ceil(self.session.level_time_left)))
        cheats = self.session.active_cheats_summary()

        hud_text = (
            f"Score: {self.session.score}     "
            f"Lives: {self.session.player.lives}     "
            f"Level: {lvl_num}/{total_lvls}     "
            f"Time: {time_left}s"
        )
        surf = self.font_medium.render(hud_text, True, COLOR_TEXT)
        self.screen.blit(surf, (28, hud_y + 12))

        sub_text = (
            f"Cheats [I:Invinc K:Skip F:Freeze L:+Life M:Fast E:Edible]: "
            f"{cheats}   |   [P/ESC]: Pause"
        )
        sub_surf = self.font_small.render(sub_text, True, COLOR_MUTED)
        self.screen.blit(sub_surf, (28, hud_y + 42))