# TODO: Move wall constants and direction mapping to maze_adapter.py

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


class Entity:
    def __init__(self, start_x: int, start_y: int) -> None:
        self.spawn_x: int = start_x
        self.spawn_y: int = start_y
        self.x: int = start_x
        self.y: int = start_y
        self.direction: tuple[int, int] = (0, 0)

    def can_move(self, grid: list[list[int]], dx: int, dy: int) -> bool:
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

    def move_if_valid(self, grid: list[list[int]], dx: int, dy: int) -> bool:
        if self.can_move(grid, dx, dy):
            self.x += dx
            self.y += dy
            self.direction = (dx, dy)
            return True
        return False

    def get_valid_directions(
        self, grid: list[list[int]]
    ) -> list[tuple[int, int]]:
        return [
            direction
            for direction in DIRECTION_BITS
            if self.can_move(grid, direction[0], direction[1])
        ]

    def reset_to_spawn(self) -> None:
        self.x = self.spawn_x
        self.y = self.spawn_y
        self.direction = (0, 0)


class Player(Entity):
    def __init__(self, start_x: int, start_y: int, lives: int = 3) -> None:
        super().__init__(start_x, start_y)
        self.lives: int = lives
        self.queued_direction: tuple[int, int] = (0, 0)

    def set_desired_direction(self, dx: int, dy: int) -> None:
        if (dx, dy) in DIRECTION_BITS:
            self.queued_direction = (dx, dy)

    def step(self, grid: list[list[int]]) -> bool:
        qdx, qdy = self.queued_direction
        if (qdx, qdy) != (0, 0) and self.move_if_valid(grid, qdx, qdy):
            return True

        cdx, cdy = self.direction
        if (cdx, cdy) != (0, 0) and self.move_if_valid(grid, cdx, cdy):
            return True

        return False

    def respawn(self) -> None:
        self.reset_to_spawn()
        self.queued_direction = (0, 0)
