import pytest

from src.entities import Entity, Ghost, Player
from src.maze_adapter import CLOSED_BLOCK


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


class TestPlayerInitialization:
    def test_default_lives(self) -> None:
        player = Player(1, 2)

        assert player.lives == 3

    def test_custom_lives(self) -> None:
        player = Player(1, 2, lives=5)

        assert player.lives == 5

    def test_initial_queued_direction(self) -> None:
        player = Player(1, 2)

        assert player.queued_direction == (0, 0)


class TestSetDesiredDirection:
    def test_valid_direction(self) -> None:
        player = Player(1, 1)

        player.set_desired_direction(0, -1)

        assert player.queued_direction == (0, -1)

    def test_all_valid_directions(self) -> None:
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]

        for dx, dy in directions:
            player = Player(1, 1)
            player.set_desired_direction(dx, dy)

            assert player.queued_direction == (dx, dy)

    def test_invalid_direction_preserves_queue(self) -> None:
        player = Player(1, 1)
        player.set_desired_direction(1, 0)

        player.set_desired_direction(1, 1)

        assert player.queued_direction == (1, 0)

    def test_zero_direction_preserves_queue(self) -> None:
        player = Player(1, 1)
        player.set_desired_direction(1, 0)

        player.set_desired_direction(0, 0)

        assert player.queued_direction == (1, 0)


class TestPlayerStep:
    def test_moves_in_queued_direction(
        self, open_grid: list[list[int]]
    ) -> None:
        player = Player(1, 1)
        player.set_desired_direction(1, 0)

        assert player.step(open_grid) is True
        assert (player.x, player.y) == (2, 1)
        assert player.direction == (1, 0)

    def test_continues_current_direction_when_turn_blocked(
        self, open_grid: list[list[int]]
    ) -> None:
        player = Player(1, 1)
        player.direction = (1, 0)
        player.set_desired_direction(0, -1)
        open_grid[1][1] = 1

        assert player.step(open_grid) is True
        assert (player.x, player.y) == (2, 1)
        assert player.direction == (1, 0)

    def test_does_not_move_when_both_directions_blocked(
        self, open_grid: list[list[int]]
    ) -> None:
        player = Player(1, 1)
        player.direction = (1, 0)
        player.set_desired_direction(0, -1)
        open_grid[1][1] = 3

        assert player.step(open_grid) is False
        assert (player.x, player.y) == (1, 1)
        assert player.direction == (1, 0)

    def test_moves_straight_without_queued_direction(
        self, open_grid: list[list[int]]
    ) -> None:
        player = Player(1, 1)
        player.direction = (1, 0)

        assert player.step(open_grid) is True
        assert (player.x, player.y) == (2, 1)

    def test_does_not_move_without_direction(
        self, open_grid: list[list[int]]
    ) -> None:
        player = Player(1, 1)

        assert player.step(open_grid) is False
        assert (player.x, player.y) == (1, 1)
        assert player.direction == (0, 0)


class TestPlayerRespawn:
    def test_resets_position(self) -> None:
        player = Player(1, 2)
        player.x = 2
        player.y = 1

        player.respawn()

        assert (player.x, player.y) == (1, 2)

    def test_resets_directions(self) -> None:
        player = Player(1, 2)
        player.direction = (1, 0)
        player.queued_direction = (0, -1)

        player.respawn()

        assert player.direction == (0, 0)
        assert player.queued_direction == (0, 0)

    def test_preserves_lives(self) -> None:
        player = Player(1, 2, lives=2)

        player.respawn()

        assert player.lives == 2


class TestGhostTimers:
    def test_edible_timer_decreases(self) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.make_edible(8.0)

        ghost.update_timers(2.0)

        assert ghost.edible_timer == 6.0

    def test_edible_timer_never_becomes_negative(self) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.make_edible(2.0)

        ghost.update_timers(5.0)

        assert ghost.edible_timer == 0.0

    def test_ghost_stops_being_edible_when_timer_expires(self) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.make_edible(2.0)

        ghost.update_timers(2.0)

        assert ghost.is_edible is False

    def test_respawn_timer_decreases(self) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.mark_eaten(5.0)

        ghost.update_timers(2.0)

        assert ghost.respawn_timer == 3.0

    def test_respawn_timer_never_becomes_negative(self) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.mark_eaten(2.0)

        ghost.update_timers(5.0)

        assert ghost.respawn_timer == 0.0

    def test_ghost_stops_waiting_when_respawn_timer_expires(
        self,
    ) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.mark_eaten(2.0)

        ghost.update_timers(2.0)

        assert ghost.is_waiting_respawn is False

    def test_edible_and_respawn_timers_update_independently(
        self,
    ) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.edible_timer = 4.0
        ghost.respawn_timer = 3.0

        ghost.update_timers(1.0)

        assert ghost.edible_timer == 3.0
        assert ghost.respawn_timer == 2.0

    def test_waiting_ghost_cannot_become_edible(self) -> None:
        ghost = Ghost(0, 0, "Blinky", (255, 50, 50))
        ghost.mark_eaten(5.0)

        ghost.make_edible(8.0)

        assert ghost.edible_timer == 0.0
        assert ghost.is_edible is False


class TestGhostAI:
    def test_ghost_does_not_move_while_waiting_to_respawn(self) -> None:
        ghost = Ghost(1, 1, "Blinky", (255, 0, 0))
        ghost.mark_eaten(respawn_delay=5.0)
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

        moved = ghost.step_ai(grid, 2, 1)

        assert moved is False
        assert (ghost.x, ghost.y) == (1, 1)

    def test_ghost_does_not_move_when_trapped(self) -> None:
        ghost = Ghost(1, 1, "Blinky", (255, 0, 0))
        grid = [[0, 0, 0], [0, CLOSED_BLOCK, 0], [0, 0, 0]]

        moved = ghost.step_ai(grid, 2, 1)

        assert moved is False
        assert (ghost.x, ghost.y) == (1, 1)

    def test_normal_ghost_moves_towards_target(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        ghost = Ghost(1, 1, "Blinky", (255, 0, 0))
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        monkeypatch.setattr("src.entities.random.random", lambda: 0.99)

        moved = ghost.step_ai(grid, 2, 1)

        assert moved is True
        assert (ghost.x, ghost.y) == (2, 1)

    def test_edible_ghost_moves_away_from_target(self) -> None:
        ghost = Ghost(1, 1, "Blinky", (255, 0, 0))
        ghost.make_edible(duration=8.0)
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

        initial_distance = abs(ghost.x - 2) + abs(ghost.y - 1)

        moved = ghost.step_ai(grid, 2, 1)

        final_distance = abs(ghost.x - 2) + abs(ghost.y - 1)

        assert moved is True
        assert final_distance > initial_distance

    def test_ghost_does_not_reverse_when_other_moves_are_available(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        ghost = Ghost(1, 1, "Blinky", (255, 0, 0))
        ghost.direction = (1, 0)
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        monkeypatch.setattr("src.entities.random.random", lambda: 0.99)

        moved = ghost.step_ai(grid, 0, 1)

        assert moved is True
        assert ghost.direction != (-1, 0)
