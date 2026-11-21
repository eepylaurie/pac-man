"""Object-oriented entities (Entity base class and Player) for Pac-Man."""

import random
from src.maze_adapter import CLOSED_BLOCK, DIRECTION_BITS


class Entity:
    """Base class for all moving maze entities
    (shared wall-collision logic)."""

    def __init__(self, start_x: int, start_y: int) -> None:
        """Initialize an entity at its starting grid coordinates.

        Args:
            start_x: Initial column index.
            start_y: Initial row index.
        """
        self.spawn_x: int = start_x
        self.spawn_y: int = start_y
        self.x: int = start_x
        self.y: int = start_y
        self.direction: tuple[int, int] = (0, 0)

    def can_move(
        self,
        grid: list[list[int]],
        dx: int,
        dy: int,
    ) -> bool:
        """Check whether moving by (dx, dy) is allowed without crossing walls.

        This method implements the shared 'do not cross walls' rule inherited
        by both Player (Pac-Man) and Ghost classes.

        Args:
            grid: 2D maze wall bitmask grid.
            dx: Horizontal step (-1, 0, or 1).
            dy: Vertical step (-1, 0, or 1).

        Returns:
            True if the corridor is open in that direction, False otherwise.
        """
        if (dx, dy) not in DIRECTION_BITS:
            return False

        height = len(grid)
        width = len(grid[0]) if height > 0 else 0
        nx = self.x + dx
        ny = self.y + dy

        if not (0 <= nx < width and 0 <= ny < height):
            return False

        if grid[ny][nx] == CLOSED_BLOCK:
            return False

        wall_bit = DIRECTION_BITS[(dx, dy)]
        if (grid[self.y][self.x] & wall_bit) != 0:
            return False

        return True

    def move_if_valid(
        self,
        grid: list[list[int]],
        dx: int,
        dy: int,
    ) -> bool:
        """Move the entity by (dx, dy) if no wall blocks the path.

        Args:
            grid: 2D maze wall bitmask grid.
            dx: Horizontal step (-1, 0, or 1).
            dy: Vertical step (-1, 0, or 1).

        Returns:
            True if the entity moved, False if blocked by a wall.
        """
        if self.can_move(grid, dx, dy):
            self.x += dx
            self.y += dy
            self.direction = (dx, dy)
            return True
        return False

    def get_valid_directions(
        self,
        grid: list[list[int]],
    ) -> list[tuple[int, int]]:
        """Return all cardinal directions (dx, dy) not blocked by a wall.

        Args:
            grid: 2D maze wall bitmask grid.

        Returns:
            List of valid (dx, dy) direction tuples.
        """
        return [
            direction
            for direction in DIRECTION_BITS
            if self.can_move(grid, direction[0], direction[1])
        ]

    def reset_to_spawn(self) -> None:
        """Teleport the entity back to its initial spawn coordinates."""
        self.x = self.spawn_x
        self.y = self.spawn_y
        self.direction = (0, 0)


class Player(Entity):
    """Pac-Man player entity controlled via keyboard directions."""

    def __init__(self, start_x: int, start_y: int, lives: int = 3) -> None:
        """Initialize the player in the center of the maze.

        Args:
            start_x: Starting column index.
            start_y: Starting row index.
            lives: Initial number of lives.
        """
        super().__init__(start_x, start_y)
        self.lives: int = lives
        self.queued_direction: tuple[int, int] = (0, 0)

    def set_desired_direction(self, dx: int, dy: int) -> None:
        """Buffer the next direction requested by the player.

        Args:
            dx: Desired horizontal step (-1, 0, or 1).
            dy: Desired vertical step (-1, 0, or 1).
        """
        if (dx, dy) in DIRECTION_BITS:
            self.queued_direction = (dx, dy)

    def step(self, grid: list[list[int]]) -> bool:
        """Advance the player one cell using buffered or current direction.

        Args:
            grid: 2D maze wall bitmask grid.

        Returns:
            True if the player moved to a new cell, False otherwise.
        """
        qdx, qdy = self.queued_direction
        if (qdx, qdy) != (0, 0) and self.move_if_valid(grid, qdx, qdy):
            return True

        cdx, cdy = self.direction
        if (cdx, cdy) != (0, 0) and self.move_if_valid(grid, cdx, cdy):
            return True

        return False

    def respawn(self) -> None:
        """Reset player position and clear buffered movement after losing a
        life."""
        self.reset_to_spawn()
        self.queued_direction = (0, 0)


class Ghost(Entity):
    """Autonomous ghost entity that chases Pac-Man or flees when edible."""

    def __init__(
        self,
        start_x: int,
        start_y: int,
        name: str,
        color: tuple[int, int, int],
    ) -> None:
        """Initialize a ghost in one of the four corners of the maze.

        Args:
            start_x: Corner column index.
            start_y: Corner row index.
            name: Ghost identifier (e.g. Blinky, Pinky, Inky, Clyde).
            color: RGB color tuple for rendering.
        """
        super().__init__(start_x, start_y)
        self.name: str = name
        self.color: tuple[int, int, int] = color
        self.edible_timer: float = 0.0
        self.respawn_timer: float = 0.0

    @property
    def is_edible(self) -> bool:
        """Return True if the ghost can currently be eaten by the player."""
        return self.edible_timer > 0.0 and self.respawn_timer <= 0.0

    @property
    def is_waiting_respawn(self) -> bool:
        """Return True if the ghost was eaten and is waiting to respawn."""
        return self.respawn_timer > 0.0

    def make_edible(self, duration: float = 8.0) -> None:
        """Make the ghost vulnerable for the specified duration in seconds.

        Args:
            duration: Edible duration in seconds.
        """
        if not self.is_waiting_respawn:
            self.edible_timer = max(self.edible_timer, duration)

    def mark_eaten(self, respawn_delay: float = 5.0) -> None:
        """Send the eaten ghost back to its corner for a cooldown period.

        Args:
            respawn_delay: Seconds before the ghost becomes active again.
        """
        self.reset_to_spawn()
        self.edible_timer = 0.0
        self.respawn_timer = respawn_delay

    def update_timers(self, dt: float) -> None:
        """Advance edible and respawn timers by elapsed seconds.

        Args:
            dt: Elapsed time in seconds.
        """
        if self.respawn_timer > 0.0:
            self.respawn_timer = max(0.0, self.respawn_timer - dt)
        if self.edible_timer > 0.0:
            self.edible_timer = max(0.0, self.edible_timer - dt)

    def step_ai(
        self,
        grid: list[list[int]],
        target_x: int,
        target_y: int,
    ) -> bool:
        """Move one step autonomously: chase when normal, flee when edible.

        Args:
            grid: 2D maze wall bitmask grid.
            target_x: Player column index.
            target_y: Player row index.

        Returns:
            True if the ghost moved, False otherwise.
        """
        if self.is_waiting_respawn:
            return False

        valid_moves = self.get_valid_directions(grid)
        if not valid_moves:
            return False

        opposite = (-self.direction[0], -self.direction[1])
        forward_moves = [m for m in valid_moves if m != opposite]
        candidates = forward_moves if forward_moves else valid_moves

        if self.is_edible:
            chosen = max(
                candidates,
                key=lambda mv: (
                    abs((self.x + mv[0]) - target_x)
                    + abs((self.y + mv[1]) - target_y)
                ),
            )
        else:
            if len(candidates) > 1 and random.random() < 0.25:
                chosen = random.choice(candidates)
            else:
                chosen = min(
                    candidates,
                    key=lambda mv: (
                        abs((self.x + mv[0]) - target_x)
                        + abs((self.y + mv[1]) - target_y)
                    ),
                )

        return self.move_if_valid(grid, chosen[0], chosen[1])
