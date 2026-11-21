"""Core game state, progression, and cheat mode manager for Pac-Man."""

from src.config import GameConfig
from src.entities import Ghost, Player
from src.maze_adapter import MazeLevel


GHOST_PROFILES: list[tuple[str, tuple[int, int, int]]] = [
    ("Blinky", (255, 50, 50)),
    ("Pinky", (255, 180, 220)),
    ("Inky", (0, 235, 255)),
    ("Clyde", (255, 165, 40)),
]

PLAYER_STEP_INTERVAL: float = 0.16
GHOST_STEP_INTERVAL: float = 0.28
EDIBLE_DURATION: float = 8.0
GHOST_RESPAWN_DELAY: float = 5.0


class GameSession:
    """Manages levels, player, ghosts, scoring, cheats, and progression."""

    def __init__(self, config: GameConfig) -> None:
        """Initialize a new game session starting at Level 1.

        Args:
            config: Validated GameConfig object.
        """
        self.config: GameConfig = config
        self.total_levels: int = max(10, len(config.levels))
        self.current_level_index: int = 0
        self.score: int = 0
        self.is_game_over: bool = False
        self.is_victory: bool = False
        self.is_paused: bool = False

        self.cheat_invincible: bool = False
        self.cheat_freeze_ghosts: bool = False
        self.cheat_speed_boost: bool = False

        self.level_time_left: float = float(config.level_max_time)
        self.player_move_accum: float = 0.0
        self.ghost_move_accum: float = 0.0

        self.maze: MazeLevel = self._create_maze_for_level(0)
        px, py = self.maze.player_spawn
        self.player: Player = Player(px, py, lives=config.lives)
        self.ghosts: list[Ghost] = self._create_ghosts()

    def _create_maze_for_level(self, level_idx: int) -> MazeLevel:
        """Create a MazeLevel using fixed seed on Level 1 and random later.

        Args:
            level_idx: Zero-based level index.

        Returns:
            Initialized MazeLevel object.
        """
        if level_idx < len(self.config.levels):
            lvl_cfg = self.config.levels[level_idx]
            width = lvl_cfg.width
            height = lvl_cfg.height
            level_seed = lvl_cfg.seed
        else:
            width = 19
            height = 19
            level_seed = 42 if level_idx == 0 else 0

        return MazeLevel(
            width=width,
            height=height,
            seed=level_seed,
            max_pacgums=self.config.pacgum,
        )

    def _create_ghosts(self) -> list[Ghost]:
        """Spawn the 4 ghosts in the 4 corners of the current maze.

        Returns:
            List of 4 Ghost instances.
        """
        ghosts: list[Ghost] = []
        for idx, (gx, gy) in enumerate(self.maze.corners):
            name, color = GHOST_PROFILES[idx % len(GHOST_PROFILES)]
            ghosts.append(Ghost(gx, gy, name=name, color=color))
        return ghosts

    def start_level(self, level_idx: int) -> None:
        """Load the specified level while keeping score and remaining lives.

        Args:
            level_idx: Zero-based level index to load.
        """
        self.current_level_index = level_idx
        self.maze = self._create_maze_for_level(level_idx)
        px, py = self.maze.player_spawn
        self.player.spawn_x = px
        self.player.spawn_y = py
        self.player.respawn()
        self.ghosts = self._create_ghosts()
        self.level_time_left = float(self.config.level_max_time)
        self.player_move_accum = 0.0
        self.ghost_move_accum = 0.0

    def update(self, dt: float) -> None:
        """Update timers, entity movements, item collection, and collisions.

        Args:
            dt: Elapsed frame time in seconds.
        """
        if self.is_paused or self.is_game_over or self.is_victory:
            return

        self.level_time_left -= dt
        if self.level_time_left <= 0.0:
            self._handle_player_hit(ignore_invincible=True)
            self.level_time_left = float(self.config.level_max_time)
            return

        for ghost in self.ghosts:
            ghost.update_timers(dt)

        step_interval = (
            PLAYER_STEP_INTERVAL * 0.5
            if self.cheat_speed_boost
            else PLAYER_STEP_INTERVAL
        )
        self.player_move_accum += dt
        if self.player_move_accum >= step_interval:
            self.player_move_accum -= step_interval
            self.player.step(self.maze.grid)
            self._check_pellets()
            self._check_ghost_collisions()

        if not self.cheat_freeze_ghosts:
            self.ghost_move_accum += dt
            if self.ghost_move_accum >= GHOST_STEP_INTERVAL:
                self.ghost_move_accum -= GHOST_STEP_INTERVAL
                for ghost in self.ghosts:
                    ghost.step_ai(self.maze.grid, self.player.x, self.player.y)
                self._check_ghost_collisions()

    def _check_pellets(self) -> None:
        """Award points when the player eats a pacgum or super-pacgum."""
        pos = (self.player.x, self.player.y)
        if pos in self.maze.pacgums:
            self.maze.pacgums.remove(pos)
            self.score += self.config.points_per_pacgum

        if pos in self.maze.super_pacgums:
            self.maze.super_pacgums.remove(pos)
            self.score += self.config.points_per_super_pacgum
            for ghost in self.ghosts:
                ghost.make_edible(EDIBLE_DURATION)

        if self.maze.remaining_pellets() == 0:
            self.advance_level()

    def _check_ghost_collisions(self) -> None:
        """Resolve encounters between the player and any active ghost."""
        for ghost in self.ghosts:
            if ghost.is_waiting_respawn:
                continue
            if ghost.x == self.player.x and ghost.y == self.player.y:
                if ghost.is_edible:
                    self.score += self.config.points_per_ghost
                    ghost.mark_eaten(GHOST_RESPAWN_DELAY)
                elif not self.cheat_invincible:
                    self._handle_player_hit()
                    return

    def _handle_player_hit(self, ignore_invincible: bool = False) -> None:
        """Deduct a life and respawn player/ghosts, or trigger Game Over.

        Args:
            ignore_invincible: If True, deducts life even when invincible.
        """
        if self.cheat_invincible and not ignore_invincible:
            return

        self.player.lives -= 1
        if self.player.lives <= 0:
            self.player.lives = 0
            self.is_game_over = True
            return

        self.player.respawn()
        for ghost in self.ghosts:
            ghost.reset_to_spawn()
            ghost.edible_timer = 0.0
            ghost.respawn_timer = 0.0

    def advance_level(self) -> None:
        """Advance to the next level or trigger Victory after all levels."""
        next_idx = self.current_level_index + 1
        if next_idx >= self.total_levels:
            self.is_victory = True
        else:
            self.start_level(next_idx)

    def toggle_invincibility(self) -> None:
        """Toggle invincibility cheat mode."""
        self.cheat_invincible = not self.cheat_invincible

    def toggle_ghost_freeze(self) -> None:
        """Toggle ghost freeze cheat mode."""
        self.cheat_freeze_ghosts = not self.cheat_freeze_ghosts

    def toggle_speed_boost(self) -> None:
        """Toggle player speed boost cheat mode."""
        self.cheat_speed_boost = not self.cheat_speed_boost

    def skip_level(self) -> None:
        """Immediately complete the current level (cheat mode)."""
        self.advance_level()

    def add_extra_life(self) -> None:
        """Grant one extra life to the player (cheat mode)."""
        self.player.lives = min(99, self.player.lives + 1)

    def make_all_ghosts_edible(self) -> None:
        """Immediately make all active ghosts edible (cheat mode)."""
        for ghost in self.ghosts:
            ghost.make_edible(EDIBLE_DURATION)

    def active_cheats_summary(self) -> str:
        """Return a short label describing currently active cheat modes.

        Returns:
            Comma-separated cheat tags, or 'OFF' if none are active.
        """
        tags: list[str] = []
        if self.cheat_invincible:
            tags.append("INVINCIBLE")
        if self.cheat_freeze_ghosts:
            tags.append("FREEZE")
        if self.cheat_speed_boost:
            tags.append("FAST")
        return ", ".join(tags) if tags else "OFF"
