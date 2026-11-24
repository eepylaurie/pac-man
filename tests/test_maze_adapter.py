import pytest

from unittest.mock import Mock

from src.maze_adapter import (
    CLOSED_BLOCK,
    WALL_EAST,
    WALL_NORTH,
    WALL_SOUTH,
    WALL_WEST,
    MazeLevel,
)


class TestMazeLevelInitialization:
    def test_default_initialization(self) -> None:
        level = MazeLevel()

        assert level.width == 19
        assert level.height == 19
        assert level.seed == 0
        assert level.max_pacgums == 42

    def test_custom_initialization(self) -> None:
        level = MazeLevel(
            width=21,
            height=23,
            seed=42,
            max_pacgums=50,
        )

        assert level.width == 21
        assert level.height == 23
        assert level.seed == 42
        assert level.max_pacgums == 50

    def test_minimum_dimensions(self) -> None:
        level = MazeLevel(width=10, height=12)

        assert level.width == 15
        assert level.height == 15

    def test_minimum_pacgum_count(self) -> None:
        level = MazeLevel(max_pacgums=0)

        assert level.max_pacgums == 1

    def test_grid_has_correct_dimensions(self) -> None:
        level = MazeLevel(width=19, height=21)

        assert len(level.grid) == 21
        assert all(len(row) == 19 for row in level.grid)

    def test_grid_contains_valid_wall_values(self) -> None:
        level = MazeLevel()

        for row in level.grid:
            for cell in row:
                assert isinstance(cell, int)
                assert not isinstance(cell, bool)
                assert 0 <= cell <= CLOSED_BLOCK

    def test_out_of_bounds_cells_are_solid(self) -> None:
        level = MazeLevel()

        assert level.is_solid_block(-1, 0)
        assert level.is_solid_block(0, -1)
        assert level.is_solid_block(level.width, 0)
        assert level.is_solid_block(0, level.height)


class TestMazeGeneration:
    def test_generator_receives_correct_arguments(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        fake_maze = [[0] * 19 for _ in range(19)]
        fake_generator = Mock()
        fake_generator.maze = fake_maze

        generator_class = Mock(return_value=fake_generator)
        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            generator_class,
        )

        MazeLevel(width=19, height=19, seed=42)

        generator_class.assert_called_once_with(
            size=(19, 19),
            perfect=False,
            entry_cell=(0, 0),
            exit_cell=(18, 18),
            seed=42,
        )

    def test_generator_output_is_copied(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        fake_maze = [[0] * 19 for _ in range(19)]
        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert level.grid == fake_maze
        assert level.grid is not fake_maze
        assert level.grid[0] is not fake_maze[0]

    def test_generator_failure_uses_fallback(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        generator_class = Mock(side_effect=RuntimeError("Generation failed"))

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            generator_class,
        )

        level = MazeLevel()

        assert len(level.grid) == 19
        assert all(len(row) == 19 for row in level.grid)

        # Fallback grid has closed outer boundaries.
        assert level.grid[0][0] & WALL_NORTH
        assert level.grid[0][0] & WALL_WEST
        assert level.grid[-1][-1] & WALL_SOUTH
        assert level.grid[-1][-1] & WALL_EAST

    def test_invalid_generator_dimensions_use_fallback(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        fake_generator = Mock()
        fake_generator.maze = [[0] * 10 for _ in range(10)]

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert len(level.grid) == 19
        assert all(len(row) == 19 for row in level.grid)
        assert level.grid[0][0] & WALL_NORTH
        assert level.grid[0][0] & WALL_WEST

    def test_invalid_generator_cell_values_use_fallback(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        fake_maze = [[0] * 19 for _ in range(19)]
        fake_maze[0][0] = 99

        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert level.grid[0][0] & WALL_NORTH
        assert level.grid[0][0] & WALL_WEST
        assert all(
            isinstance(cell, int) and 0 <= cell <= CLOSED_BLOCK
            for row in level.grid
            for cell in row
        )


class TestPlayerSpawn:
    def test_player_spawn_is_inside_grid(self) -> None:
        level = MazeLevel()

        x, y = level.player_spawn

        assert 0 <= x < level.width
        assert 0 <= y < level.height

    def test_player_spawn_is_not_solid(self) -> None:
        level = MazeLevel()

        x, y = level.player_spawn

        assert not level.is_solid_block(x, y)

    def test_player_spawn_is_center_when_center_is_open(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        fake_maze = [[0] * 19 for _ in range(19)]
        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert level.player_spawn == (9, 9)

    def test_player_spawn_uses_nearest_open_cell(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        fake_maze = [[CLOSED_BLOCK] * 19 for _ in range(19)]
        fake_maze[9][9] = CLOSED_BLOCK
        fake_maze[8][8] = 0

        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert level.player_spawn == (8, 8)


class TestReachableCells:
    def test_returns_player_spawn(self) -> None:
        level = MazeLevel()

        reachable = level.get_reachable_cells()

        assert level.player_spawn in reachable

    def test_does_not_return_duplicate_cells(self) -> None:
        level = MazeLevel()

        reachable = level.get_reachable_cells()

        assert len(reachable) == len(set(reachable))

    def test_does_not_include_solid_blocks(self) -> None:
        level = MazeLevel()

        reachable = level.get_reachable_cells()

        for x, y in reachable:
            assert not level.is_solid_block(x, y)

    def test_finds_all_cells_in_open_grid(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        fake_maze = [[0] * 19 for _ in range(19)]
        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        reachable = level.get_reachable_cells()

        assert len(reachable) == 19 * 19

    def test_does_not_cross_a_wall(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        fake_maze = [[CLOSED_BLOCK] * 19 for _ in range(19)]

        # Create two open cells next to each other.
        fake_maze[9][9] = WALL_EAST
        fake_maze[9][10] = WALL_WEST

        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert level.player_spawn == (9, 9)

        reachable = level.get_reachable_cells()

        assert (9, 9) in reachable
        assert (10, 9) not in reachable

    def test_does_not_cross_inconsistent_walls(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        fake_maze = [[CLOSED_BLOCK] * 19 for _ in range(19)]

        # The current cell has an open east wall.
        # The neighboring cell still has a closed west wall.
        fake_maze[9][9] = 0
        fake_maze[9][10] = WALL_WEST

        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()
        reachable = level.get_reachable_cells()

        assert (9, 9) in reachable
        assert (10, 9) not in reachable


class TestPelletPlacement:
    def test_places_exactly_four_super_pacgums(self) -> None:
        level = MazeLevel()

        assert len(level.super_pacgums) == 4

    def test_places_super_pacgums_in_all_four_corners(self) -> None:
        level = MazeLevel()

        assert level.super_pacgums == set(level.corners)

    def test_super_pacgums_are_reachable(self) -> None:
        level = MazeLevel()

        reachable = set(level.get_reachable_cells())

        assert level.super_pacgums.issubset(reachable)

    def test_regular_pacgums_do_not_overlap_super_pacgums(self) -> None:
        level = MazeLevel()

        assert level.pacgums.isdisjoint(level.super_pacgums)

    def test_no_pellets_are_placed_on_player_spawn(self) -> None:
        level = MazeLevel()

        assert level.player_spawn not in level.pacgums
        assert level.player_spawn not in level.super_pacgums

    def test_regular_pacgum_count_does_not_exceed_maximum(self) -> None:
        level = MazeLevel(max_pacgums=10)

        assert len(level.pacgums) <= 10

    def test_pellet_placement_is_deterministic_with_fixed_seed(self) -> None:
        first = MazeLevel(seed=42)
        second = MazeLevel(seed=42)

        assert first.pacgums == second.pacgums
        assert first.super_pacgums == second.super_pacgums

    def test_remaining_pellets_counts_both_types(self) -> None:
        level = MazeLevel()

        expected = len(level.pacgums) + len(level.super_pacgums)

        assert level.remaining_pellets() == expected

    def test_zero_seed_uses_unseeded_random_generator(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        random_instance = Mock()
        random_instance.sample.return_value = []

        random_class = Mock(return_value=random_instance)

        monkeypatch.setattr(
            "src.maze_adapter.random.Random",
            random_class,
        )

        MazeLevel(seed=0)

        random_class.assert_called_once_with()

    def test_no_regular_pacgums_when_only_spawn_is_reachable(
        self,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        fake_maze = [[CLOSED_BLOCK] * 19 for _ in range(19)]
        fake_maze[9][9] = 0

        fake_generator = Mock()
        fake_generator.maze = fake_maze

        monkeypatch.setattr(
            "src.maze_adapter.MazeGenerator",
            Mock(return_value=fake_generator),
        )

        level = MazeLevel()

        assert level.pacgums == set()
        assert level.remaining_pellets() == 0
