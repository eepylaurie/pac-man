import pytest

from src.config import GameConfig, LevelConfig
from src.game_state import GameSession


class TestGameSessionInitialization:
    def test_default_initialization(self) -> None:
        session = GameSession(GameConfig())

        assert session.total_levels == 10
        assert session.current_level_index == 0
        assert session.score == 0

        assert session.is_game_over is False
        assert session.is_victory is False
        assert session.is_paused is False

        assert session.level_time_left == 90.0
        assert session.player_move_accum == 0.0
        assert session.ghost_move_accum == 0.0

        assert session.maze.width == 19
        assert session.maze.height == 19

    def test_initialization_uses_configured_level(self) -> None:
        config = GameConfig(
            levels=[
                LevelConfig(width=17, height=21, seed=42),
            ]
        )

        session = GameSession(config)

        assert session.maze.width == 17
        assert session.maze.height == 21
        assert session.maze.seed == 42

    def test_player_starts_at_maze_spawn(self) -> None:
        config = GameConfig(lives=5)
        session = GameSession(config)

        assert (session.player.x, session.player.y) == (
            session.maze.player_spawn
        )
        assert session.player.spawn_x == session.maze.player_spawn[0]
        assert session.player.spawn_y == session.maze.player_spawn[1]
        assert session.player.lives == 5

    def test_creates_four_ghosts_in_maze_corners(self) -> None:
        session = GameSession(GameConfig())

        assert len(session.ghosts) == 4

        ghost_positions = [(ghost.x, ghost.y) for ghost in session.ghosts]

        assert ghost_positions == session.maze.corners

    def test_ghosts_have_expected_profiles(self) -> None:
        session = GameSession(GameConfig())

        expected_names = ["Blinky", "Pinky", "Inky", "Clyde"]

        actual_names = [ghost.name for ghost in session.ghosts]

        assert actual_names == expected_names


class TestLevelProgression:
    def test_first_level_uses_configured_seed(self) -> None:
        config = GameConfig(
            levels=[
                LevelConfig(width=17, height=19, seed=42),
            ]
        )

        session = GameSession(config)

        assert session.maze.seed == 42

    def test_next_level_uses_its_configured_dimensions(self) -> None:
        config = GameConfig(
            levels=[
                LevelConfig(width=19, height=19, seed=42),
                LevelConfig(width=21, height=17, seed=123),
            ]
        )

        session = GameSession(config)
        session.start_level(1)

        assert session.maze.width == 21
        assert session.maze.height == 17
        assert session.maze.seed == 123

    def test_unconfigured_level_uses_default_dimensions(self) -> None:
        config = GameConfig(
            levels=[
                LevelConfig(width=19, height=19, seed=42),
            ]
        )

        session = GameSession(config)
        session.start_level(1)

        assert session.maze.width == 19
        assert session.maze.height == 19
        assert session.maze.seed == 0

    def test_start_level_resets_timers_and_accumulators(self) -> None:
        session = GameSession(GameConfig())

        session.level_time_left = 25.0
        session.player_move_accum = 0.1
        session.ghost_move_accum = 0.2

        session.start_level(1)

        assert session.level_time_left == 90.0
        assert session.player_move_accum == 0.0
        assert session.ghost_move_accum == 0.0

    def test_start_level_preserves_score_and_lives(self) -> None:
        session = GameSession(GameConfig())

        session.score = 500
        session.player.lives = 2

        session.start_level(1)

        assert session.score == 500
        assert session.player.lives == 2

    def test_start_level_resets_ghosts(self) -> None:
        session = GameSession(GameConfig())

        old_ghosts = session.ghosts

        session.start_level(1)

        assert len(session.ghosts) == 4
        assert session.ghosts is not old_ghosts

        for ghost, corner in zip(session.ghosts, session.maze.corners):
            assert (ghost.x, ghost.y) == corner

    def test_start_level_resets_player_position(self) -> None:
        session = GameSession(GameConfig())

        session.player.x += 1
        session.player.y += 1

        session.start_level(1)

        assert (session.player.x, session.player.y) == (
            session.maze.player_spawn
        )

    def test_start_level_resets_player_directions(self) -> None:
        session = GameSession(GameConfig())
        session.player.direction = (1, 0)
        session.player.queued_direction = (0, 1)

        session.start_level(1)

        assert session.player.direction == (0, 0)
        assert session.player.queued_direction == (0, 0)

    def test_start_level_resets_ghost_timers(self) -> None:
        session = GameSession(GameConfig())

        for ghost in session.ghosts:
            ghost.make_edible(8.0)
            ghost.mark_eaten(5.0)

        session.start_level(1)

        for ghost in session.ghosts:
            assert ghost.edible_timer == 0.0
            assert ghost.respawn_timer == 0.0

    def test_advancing_after_final_level_triggers_victory(self) -> None:
        session = GameSession(GameConfig())
        session.current_level_index = session.total_levels - 1

        session.advance_level()

        assert session.is_victory is True
        assert session.current_level_index == session.total_levels - 1

    def test_advancing_level_preserves_score_and_lives(self) -> None:
        session = GameSession(GameConfig())
        session.score = 750
        session.player.lives = 2

        session.advance_level()

        assert session.current_level_index == 1
        assert session.score == 750
        assert session.player.lives == 2

    def test_advancing_level_creates_new_maze(self) -> None:
        session = GameSession(GameConfig())
        old_maze = session.maze

        session.advance_level()

        assert session.current_level_index == 1
        assert session.maze is not old_maze
        assert session.maze.remaining_pellets() > 0

    def test_advancing_level_resets_player_state(self) -> None:
        session = GameSession(GameConfig())
        session.player.x = 5
        session.player.y = 5
        session.player.direction = (1, 0)
        session.player.queued_direction = (0, 1)

        session.advance_level()

        assert (session.player.x, session.player.y) == (
            session.player.spawn_x,
            session.player.spawn_y,
        )
        assert session.player.direction == (0, 0)
        assert session.player.queued_direction == (0, 0)


class TestPelletCollection:
    def test_collecting_pacgum_awards_configured_points(self) -> None:
        config = GameConfig(points_per_pacgum=25)
        session = GameSession(config)

        pos = (session.player.x, session.player.y)
        other = next(
            cell for cell in session.maze.get_reachable_cells() if cell != pos
        )

        session.maze.pacgums = {pos, other}
        session.maze.super_pacgums = set()

        session._check_pellets()

        assert session.score == 25

    def test_collecting_pacgum_removes_it_from_maze(self) -> None:
        session = GameSession(GameConfig())

        pos = (session.player.x, session.player.y)
        other = next(
            cell for cell in session.maze.get_reachable_cells() if cell != pos
        )

        session.maze.pacgums = {pos, other}
        session.maze.super_pacgums = set()

        session._check_pellets()

        assert pos not in session.maze.pacgums

    def test_collecting_super_pacgum_awards_configured_points(self) -> None:
        config = GameConfig(points_per_super_pacgum=75)
        session = GameSession(config)

        pos = (session.player.x, session.player.y)
        other = next(
            cell for cell in session.maze.get_reachable_cells() if cell != pos
        )

        session.maze.pacgums = {other}
        session.maze.super_pacgums = {pos}

        session._check_pellets()

        assert session.score == 75
        assert pos not in session.maze.super_pacgums

    def test_super_pacgum_makes_all_ghosts_edible(self) -> None:
        session = GameSession(GameConfig())

        pos = (session.player.x, session.player.y)
        other = next(
            cell for cell in session.maze.get_reachable_cells() if cell != pos
        )

        session.maze.pacgums = {other}
        session.maze.super_pacgums = {pos}

        session._check_pellets()

        assert all(ghost.is_edible for ghost in session.ghosts)

    def test_collecting_last_pellet_advances_level(self) -> None:
        session = GameSession(GameConfig())

        pos = (session.player.x, session.player.y)
        session.maze.pacgums = {pos}
        session.maze.super_pacgums = set()

        session._check_pellets()

        assert session.current_level_index == 1

    def test_collecting_pacgum_does_not_award_points_twice(self) -> None:
        session = GameSession(GameConfig())

        pos = (session.player.x, session.player.y)
        other = next(
            cell for cell in session.maze.get_reachable_cells() if cell != pos
        )

        session.maze.pacgums = {pos, other}
        session.maze.super_pacgums = set()

        session._check_pellets()
        session._check_pellets()

        assert session.score == session.config.points_per_pacgum


class TestGhostCollisions:
    def test_normal_ghost_collision_deducts_one_life(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        initial_lives = session.player.lives

        ghost.x = session.player.x
        ghost.y = session.player.y

        session._check_ghost_collisions()

        assert session.player.lives == initial_lives - 1

    def test_player_respawns_at_original_position(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]

        spawn = (session.player.spawn_x, session.player.spawn_y)

        session.player.x += 1
        ghost.x = session.player.x
        ghost.y = session.player.y

        session._check_ghost_collisions()

        assert (session.player.x, session.player.y) == spawn

    def test_ghosts_reset_after_player_loses_life(self) -> None:
        session = GameSession(GameConfig())
        triggering_ghost = session.ghosts[0]

        for ghost in session.ghosts:
            ghost.x += 1
            ghost.y += 1

        triggering_ghost.x = session.player.x
        triggering_ghost.y = session.player.y

        session._check_ghost_collisions()

        for ghost in session.ghosts:
            assert (ghost.x, ghost.y) == (
                ghost.spawn_x,
                ghost.spawn_y,
            )
            assert ghost.edible_timer == 0.0
            assert ghost.respawn_timer == 0.0

    def test_edible_ghost_collision_awards_points(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        initial_score = session.score
        initial_lives = session.player.lives

        ghost.make_edible(8.0)
        ghost.x = session.player.x
        ghost.y = session.player.y

        session._check_ghost_collisions()

        assert session.score == (
            initial_score + session.config.points_per_ghost
        )
        assert session.player.lives == initial_lives

    def test_eaten_ghost_enters_respawn_waiting_state(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]

        ghost.make_edible(8.0)
        ghost.x = session.player.x
        ghost.y = session.player.y

        session._check_ghost_collisions()

        assert ghost.is_waiting_respawn is True

    def test_losing_final_life_triggers_game_over(self) -> None:
        session = GameSession(GameConfig(lives=1))
        ghost = session.ghosts[0]

        ghost.x = session.player.x
        ghost.y = session.player.y

        session._check_ghost_collisions()

        assert session.player.lives == 0
        assert session.is_game_over is True

    def test_waiting_ghost_cannot_collide_with_player(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        initial_lives = session.player.lives

        ghost.mark_eaten(5.0)
        ghost.x = session.player.x
        ghost.y = session.player.y

        session._check_ghost_collisions()

        assert session.player.lives == initial_lives


class TestGameSessionUpdate:
    def test_level_timer_decreases(self) -> None:
        session = GameSession(GameConfig())
        initial_time = session.level_time_left

        session.update(1.0)

        assert session.level_time_left == initial_time - 1.0

    def test_player_moves_after_movement_interval(self) -> None:
        session = GameSession(GameConfig())
        initial_position = (session.player.x, session.player.y)

        valid_directions = session.player.get_valid_directions(
            session.maze.grid
        )
        assert valid_directions

        dx, dy = valid_directions[0]
        session.player.set_desired_direction(dx, dy)

        session.update(0.16)

        new_position = (session.player.x, session.player.y)

        assert new_position == (
            initial_position[0] + dx,
            initial_position[1] + dy,
        )

    def test_player_accumulator_preserves_leftover_time(self) -> None:
        session = GameSession(GameConfig())

        session.update(0.20)

        assert session.player_move_accum == pytest.approx(0.04)

    def test_ghosts_move_after_movement_interval(self) -> None:
        session = GameSession(GameConfig())
        initial_positions = [(ghost.x, ghost.y) for ghost in session.ghosts]

        session.update(0.28)

        new_positions = [(ghost.x, ghost.y) for ghost in session.ghosts]

        assert new_positions != initial_positions

    def test_ghost_accumulator_preserves_leftover_time(self) -> None:
        session = GameSession(GameConfig())

        session.update(0.30)

        assert session.ghost_move_accum == pytest.approx(0.02)

    def test_paused_game_does_not_update(self) -> None:
        session = GameSession(GameConfig())
        session.is_paused = True

        initial_time = session.level_time_left
        initial_player_position = (session.player.x, session.player.y)

        session.update(1.0)

        assert session.level_time_left == initial_time
        assert (session.player.x, session.player.y) == initial_player_position

    def test_game_over_prevents_updates(self) -> None:
        session = GameSession(GameConfig())
        session.is_game_over = True

        initial_time = session.level_time_left

        session.update(1.0)

        assert session.level_time_left == initial_time

    def test_victory_prevents_updates(self) -> None:
        session = GameSession(GameConfig())
        session.is_victory = True

        initial_time = session.level_time_left

        session.update(1.0)

        assert session.level_time_left == initial_time

    def test_timeout_costs_life_and_resets_timer(self) -> None:
        session = GameSession(GameConfig())
        initial_lives = session.player.lives

        session.update(session.level_time_left)

        assert session.player.lives == initial_lives - 1
        assert session.level_time_left == float(session.config.level_max_time)

    def test_player_moves_only_once_per_update_with_large_dt(self) -> None:
        session = GameSession(GameConfig())
        initial_position = (session.player.x, session.player.y)

        valid_directions = session.player.get_valid_directions(
            session.maze.grid
        )
        assert valid_directions

        dx, dy = valid_directions[0]
        session.player.set_desired_direction(dx, dy)

        session.update(0.50)

        expected_position = (
            initial_position[0] + dx,
            initial_position[1] + dy,
        )

        assert (session.player.x, session.player.y) == expected_position
        assert session.player_move_accum == pytest.approx(0.34)

    def test_ghosts_move_only_once_per_update_with_large_dt(self) -> None:
        session = GameSession(GameConfig())
        initial_positions = [(ghost.x, ghost.y) for ghost in session.ghosts]

        session.update(0.60)

        new_positions = [(ghost.x, ghost.y) for ghost in session.ghosts]

        assert new_positions != initial_positions
        assert session.ghost_move_accum == pytest.approx(0.32)

    def test_paused_game_does_not_update_ghost_timers(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        ghost.make_edible(8.0)
        session.is_paused = True

        session.update(2.0)

        assert ghost.edible_timer == pytest.approx(8.0)

    def test_game_over_does_not_update_ghost_timers(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        ghost.make_edible(8.0)
        session.is_game_over = True

        session.update(2.0)

        assert ghost.edible_timer == pytest.approx(8.0)

    def test_victory_does_not_update_ghost_timers(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        ghost.make_edible(8.0)
        session.is_victory = True

        session.update(2.0)

        assert ghost.edible_timer == pytest.approx(8.0)


class TestGhostTimerUpdates:
    def test_edible_timer_decreases_during_update(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        ghost.make_edible(8.0)

        session.update(2.0)

        assert ghost.edible_timer == pytest.approx(6.0)

    def test_respawn_timer_decreases_during_update(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        ghost.mark_eaten(5.0)

        session.update(2.0)

        assert ghost.respawn_timer == pytest.approx(3.0)

    def test_ghost_timers_do_not_update_after_timeout(self) -> None:
        session = GameSession(GameConfig())
        ghost = session.ghosts[0]
        ghost.edible_timer = 8.0
        ghost.respawn_timer = 5.0
        session.player.lives = 1

        session.update(session.level_time_left)

        assert session.is_game_over is True
        assert ghost.edible_timer == 8.0
        assert ghost.respawn_timer == 5.0
