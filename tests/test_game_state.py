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
