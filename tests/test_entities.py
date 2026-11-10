import pytest

from src.entities import Entity


@pytest.fixture
def entity() -> Entity:
    return Entity(1, 1)


@pytest.fixture
def open_grid() -> list[list[int]]:
    return [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
    ]


class TestEntityInitialization:
    def test_initial_position(self) -> None:
        entity = Entity(2, 1)

        assert entity.x == 2
        assert entity.y == 1

    def test_spawn_position(self) -> None:
        entity = Entity(2, 1)

        assert entity.spawn_x == 2
        assert entity.spawn_y == 1

    def test_initial_direction(self) -> None:
        entity = Entity(1, 1)

        assert entity.direction == (0, 0)


class TestCanMove:
    @pytest.mark.parametrize(
        "dx, dy",
        [(0, -1), (1, 0), (0, 1), (-1, 0)],
    )
    def test_can_move_in_open_direction(
        self, entity: Entity, open_grid: list[list[int]], dx: int, dy: int
    ) -> None:
        assert entity.can_move(open_grid, dx, dy) is True

    @pytest.mark.parametrize(
        "wall_bit, dx, dy",
        [
            (1, 0, -1),
            (2, 1, 0),
            (4, 0, 1),
            (8, -1, 0),
        ],
    )
    def test_cannot_move_through_wall(
        self,
        entity: Entity,
        open_grid: list[list[int]],
        wall_bit: int,
        dx: int,
        dy: int,
    ) -> None:
        open_grid[1][1] = wall_bit

        assert entity.can_move(open_grid, dx, dy) is False

    def test_cannot_move_outside_grid(self) -> None:
        entity = Entity(0, 0)
        grid = [[0, 0], [0, 0]]

        assert entity.can_move(grid, -1, 0) is False
        assert entity.can_move(grid, 0, -1) is False

    def test_cannot_move_into_closed_block(
        self, entity: Entity, open_grid: list[list[int]]
    ) -> None:
        open_grid[1][2] = 15

        assert entity.can_move(open_grid, 1, 0) is False

    @pytest.mark.parametrize(
        "dx, dy",
        [(0, 0), (1, 1), (-1, -1), (2, 0)],
    )
    def test_rejects_invalid_direction(
        self, entity: Entity, open_grid: list[list[int]], dx: int, dy: int
    ) -> None:
        assert entity.can_move(open_grid, dx, dy) is False


class TestMoveIfValid:
    def test_successful_movement(
        self, entity: Entity, open_grid: list[list[int]]
    ) -> None:
        result = entity.move_if_valid(open_grid, 1, 0)

        assert result is True
        assert entity.x == 2
        assert entity.y == 1
        assert entity.direction == (1, 0)

    def test_blocked_movement_does_not_change_position(
        self, entity: Entity, open_grid: list[list[int]]
    ) -> None:
        open_grid[1][1] = 2

        result = entity.move_if_valid(open_grid, 1, 0)

        assert result is False
        assert entity.x == 1
        assert entity.y == 1
        assert entity.direction == (0, 0)


class TestGetValidDirections:
    def test_returns_all_open_directions(
        self, entity: Entity, open_grid: list[list[int]]
    ) -> None:
        expected = [
            (0, -1),
            (1, 0),
            (0, 1),
            (-1, 0),
        ]

        assert entity.get_valid_directions(open_grid) == expected

    def test_returns_only_unblocked_directions(
        self, entity: Entity, open_grid: list[list[int]]
    ) -> None:
        open_grid[1][1] = 3  # North and east walls

        expected = [
            (0, 1),
            (-1, 0),
        ]

        assert entity.get_valid_directions(open_grid) == expected

    def test_returns_empty_list_when_surrounded(
        self, entity: Entity, open_grid: list[list[int]]
    ) -> None:
        open_grid[1][1] = 15

        assert entity.get_valid_directions(open_grid) == []


class TestResetToSpawn:
    def test_resets_position(self, entity: Entity) -> None:
        entity.x = 2
        entity.y = 0

        entity.reset_to_spawn()

        assert entity.x == 1
        assert entity.y == 1

    def test_resets_direction(self, entity: Entity) -> None:
        entity.direction = (1, 0)

        entity.reset_to_spawn()

        assert entity.direction == (0, 0)
