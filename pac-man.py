"""Command-line entry point for the 42 Pac-Man project."""

from pathlib import Path
import sys

from src.config import load_config
from src.highscore import HighscoreManager


def main(argv: list[str] | None = None) -> int:
    """Validate CLI arguments, load config, and launch the Pac-Man UI.

    Args:
        argv: Optional list of command-line arguments (defaults to sys.argv).

    Returns:
        Exit status code (0 on success, 1 on user/configuration error).
    """
    args = argv if argv is not None else sys.argv
    if len(args) != 2:
        print(
            "Error: Expected exactly one argument "
            "(a JSON configuration file).\n"
            "Usage: python3 pac-man.py <config.json>"
        )
        return 1

    config_path = args[1]
    try:
        config = load_config(config_path)
    except ValueError as exc:
        print(f"Configuration Error: {exc}")
        return 1
    except Exception as exc:
        print(f"Unexpected error while loading configuration: {exc}")
        return 1

    try:
        highscores = HighscoreManager(Path(config.highscore_filename))
        from src.ui import PacManApp

        app = PacManApp(config, highscores)
        app.run()
    except KeyboardInterrupt:
        print("\nGame closed by user.")
    except Exception as exc:
        print(f"Runtime Error: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
