"""Adapter module for integrating the external MazeGenerator package."""

from collections import deque
import random

try:
    from mazegenerator.mazegenerator import MazeGenerator
except ImportError:
    from mazegenerator import MazeGenerator


WALL_NORTH: int = 1
WALL_EAST: int = 2
WALL_SOUTH: int = 4
WALL_WEST: int = 8
CLOSED_BLOCK: int = 15

DIRECTION_BITS: dict[tuple[int, int], int] = {
    (0, -1): WALL_NORTH,
    (1, 0): WALL_EAST,
    (0, 1): WALL_SOUTH,
    (-1, 0): WALL_WEST,
}


class MazeLevel:
    """Represents a generated Pac-Man level grid, pacgums, and spawns."""

    def __init__(
        self,
        width: int = 19,
        height: int = 19,
        seed: int = 0,
        max_pacgums: int = 42,
    ) -> None:
        """Generate a new maze using the assigned MazeGenerator package.

        Args:
            width: Number of columns in the maze.
            height: Number of rows in the maze.
            seed: Random seed (positive int for fixed seed, 0 for random).
            max_pacgums: Target number of standard pacgums in the corridors.
        """
        self.width: int = max(15, width)
        self.height: int = max(15, height)
        self.seed: int = seed
        self.max_pacgums: int = max(1, max_pacgums)

        self.grid: list[list[int]] = self._build_grid()
        self.player_spawn: tuple[int, int] = self._find_center_spawn()
        self.corners: list[tuple[int, int]] = [
            (0, 0),
            (self.width - 1, 0),
            (0, self.height - 1),
            (self.width - 1, self.height - 1),
        ]
        self.pacgums: set[tuple[int, int]] = set()
        self.super_pacgums: set[tuple[int, int]] = set()
        self._populate_items()

    def _build_grid(self) -> list[list[int]]:
        """Invoke the external MazeGenerator with perfect=False safely.

        Returns:
            2D list of wall bitmask integers (0..15).
        """
        try:
            generator = MazeGenerator(
                size=(self.width, self.height),
                perfect=False,
                entry_cell=(0, 0),
                exit_cell=(self.width - 1, self.height - 1),
                seed=self.seed,
            )
            maze_data = generator.maze
            if (
                isinstance(maze_data, list)
                and len(maze_data) == self.height
                and all(
                    isinstance(row, list)
                    and len(row) == self.width
                    and all(
                        isinstance(cell, int)
                        and not isinstance(cell, bool)
                        and 0 <= cell <= CLOSED_BLOCK
                        for cell in row
                    )
                    for row in maze_data
                )
            ):
                return [list(row) for row in maze_data]
        except Exception as exc:
            print(
                f"[MAZE WARNING] External MazeGenerator failed ({exc}). "
                "Using fallback corridor grid."
            )

        return self._create_fallback_grid()

    def _create_fallback_grid(self) -> list[list[int]]:
        """Create a safe open border grid if the external generator fails.

        Returns:
            Fallback 2D wall bitmask grid.
        """
        grid = [[0 for _ in range(self.width)] for _ in range(self.height)]
        for x in range(self.width):
            grid[0][x] |= WALL_NORTH
            grid[self.height - 1][x] |= WALL_SOUTH
        for y in range(self.height):
            grid[y][0] |= WALL_WEST
            grid[y][self.width - 1] |= WALL_EAST
        return grid

    def is_solid_block(self, x: int, y: int) -> bool:
        """Check whether a cell is a completely closed block (the '42' logo).

        Args:
            x: Column index.
            y: Row index.

        Returns:
            True if all 4 walls are closed (value 15) or out of bounds.
        """
        if not (0 <= x < self.width and 0 <= y < self.height):
            return True
        return self.grid[y][x] == CLOSED_BLOCK

    def _find_center_spawn(self) -> tuple[int, int]:
        """Find the middle cell of the maze (or nearest open corridor).

        Returns:
            Tuple (x, y) for the player's starting coordinates.
        """
        cx = self.width // 2
        cy = self.height // 2
        if not self.is_solid_block(cx, cy):
            return (cx, cy)

        for radius in range(1, max(self.width, self.height)):
            for dy in range(-radius, radius + 1):
                for dx in range(-radius, radius + 1):
                    nx, ny = cx + dx, cy + dy
                    if (
                        0 <= nx < self.width
                        and 0 <= ny < self.height
                        and not self.is_solid_block(nx, ny)
                    ):
                        return (nx, ny)
        return (0, 0)

    def get_reachable_cells(self) -> list[tuple[int, int]]:
        """Find all corridor cells reachable from the player's spawn via BFS.

        Returns:
            List of reachable (x, y) coordinates.
        """
        visited: set[tuple[int, int]] = {self.player_spawn}
        queue: deque[tuple[int, int]] = deque([self.player_spawn])
        ordered: list[tuple[int, int]] = []

        opposite_bits = {
            WALL_NORTH: WALL_SOUTH,
            WALL_EAST: WALL_WEST,
            WALL_SOUTH: WALL_NORTH,
            WALL_WEST: WALL_EAST,
        }

        while queue:
            x, y = queue.popleft()
            ordered.append((x, y))
            cell_mask = self.grid[y][x]

            for (dx, dy), bit in DIRECTION_BITS.items():
                nx, ny = x + dx, y + dy

                if not (0 <= nx < self.width and 0 <= ny < self.height):
                    continue

                neighbor = (nx, ny)
                neighbor_mask = self.grid[ny][nx]

                if neighbor in visited or self.is_solid_block(nx, ny):
                    continue

                if cell_mask & bit:
                    continue

                if neighbor_mask & opposite_bits[bit]:
                    continue

                visited.add((nx, ny))
                queue.append((nx, ny))

        return ordered

    def _populate_items(self) -> None:
        """Place 4 corner super-pacgums and corridor pacgums."""
        reachable = self.get_reachable_cells()
        reachable_set = set(reachable)

        for corner in self.corners:
            if corner in reachable_set:
                self.super_pacgums.add(corner)

        candidates = [
            cell
            for cell in reachable
            if cell != self.player_spawn and cell not in self.super_pacgums
        ]

        if self.seed == 0:
            rng = random.Random()
        else:
            rng = random.Random(self.seed)

        if len(candidates) > self.max_pacgums:
            chosen = rng.sample(candidates, self.max_pacgums)
            self.pacgums = set(chosen)
        else:
            self.pacgums = set(candidates)

    def remaining_pellets(self) -> int:
        """Return the total number of remaining pacgums and super-pacgums.

        Returns:
            Count of uneaten pacgums + super-pacgums.
        """
        return len(self.pacgums) + len(self.super_pacgums)
