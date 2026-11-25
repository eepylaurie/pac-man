#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD_ENV="${PROJECT_ROOT}/.venv-build"
DIST_DIR="${PROJECT_ROOT}/dist"
APP_NAME="pacman"

cd "$PROJECT_ROOT"

echo "==> Creating isolated build environment..."
python3.10 -m venv "$BUILD_ENV"
source "${BUILD_ENV}/bin/activate"

echo "==> Installing dependencies..."
python -m pip install --upgrade pip
python -m pip install pygame-ce "mazegenerator @ file://${PROJECT_ROOT}/mazegenerator-2.1.0-py3-none-any.whl"
python -m pip install --no-deps .
python -m pip install pyinstaller

echo "==> Building Linux executable..."
pyinstaller \
    --noconfirm \
    --clean \
    --onedir \
    --name "$APP_NAME" \
    --distpath "${DIST_DIR}/pyinstaller" \
    --workpath "${PROJECT_ROOT}/build/pyinstaller" \
    --specpath "${PROJECT_ROOT}/build" \
    --collect-all pygame \
    --collect-all mazegenerator \
    pac-man.py

echo "==> Preparing distribution..."
PACKAGE_DIR="${DIST_DIR}/${APP_NAME}"
mkdir -p "$PACKAGE_DIR"

cp -R "${DIST_DIR}/pyinstaller/${APP_NAME}/." "$PACKAGE_DIR/"
cp config.json "$PACKAGE_DIR/config.json"

cat > "${PACKAGE_DIR}/run.sh" <<'LAUNCHER'
#!/usr/bin/env bash
set -euo pipefail

APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/pacman"

mkdir -p "$DATA_DIR"

if [[ ! -f "${DATA_DIR}/config.json" ]]; then
    cp "${APP_DIR}/config.json" "${DATA_DIR}/config.json"
fi

cd "$DATA_DIR"
exec "${APP_DIR}/pacman" "${DATA_DIR}/config.json"
LAUNCHER

chmod +x "${PACKAGE_DIR}/run.sh"

cat > "${PACKAGE_DIR}/README.txt" <<'INSTRUCTIONS'
PAC-MAN - Linux x86_64

REQUIREMENTS
- 64-bit Linux
- A graphical desktop environment

STARTING THE GAME
1. Extract the complete ZIP archive.
2. Open a terminal in the extracted pacman directory.
3. Run: ./run.sh

GAMEPLAY
- Collect all Pac-Gums and Super Pac-Gums to advance.
- Super Pac-Gums make ghosts temporarily edible.
- Complete all 10 levels without losing all lives to win.

CONTROLS
Movement:
- Arrow keys or W / A / S / D
- Z also moves up; Q also moves left

Pause / Resume:
- P or ESC

PAUSE MENU
- Up / Down or W / S: Navigate
- Enter / Space: Select
- P / ESC: Resume

MAIN MENU
- Up / Down or W / S: Navigate
- Enter: Select
- Space: Start a new game
- ESC: Exit

CHEAT MODE (DURING GAMEPLAY)
- I: Toggle invincibility
- K: Skip the current level
- F: Toggle ghost freeze
- L: Add one extra life
- M: Toggle increased player speed
- E: Make all ghosts edible

CONFIGURATION
On first launch, config.json is copied to:
$XDG_DATA_HOME/pacman/config.json

If XDG_DATA_HOME is not set:
~/.local/share/pacman/config.json

Edit this copy to customize the game. Available settings:

- highscore_filename: High-score file name
- lives: Starting number of lives
- pacgum: Number of Pac-Gums
- points_per_pacgum: Points per Pac-Gum
- points_per_super_pacgum: Points per Super Pac-Gum
- points_per_ghost: Points per ghost
- level_max_time: Time limit per level, in seconds
- levels: Maze settings for each level
  - width: Maze width
  - height: Maze height
  - seed: Maze generation seed

Configuration files use JSON syntax. Lines beginning with # or //
are treated as comments.

Invalid or missing numeric settings use safe defaults. Values outside
the allowed ranges are clamped. Unknown settings are ignored.
The game uses 10 levels; missing levels are generated or padded
with default settings.

HIGH SCORES
High scores are saved in the configured highscore_filename.
By default, the file is highscores.json in the game data directory.

IMPORTANT
Extract and keep the complete ZIP archive together.
Do not move or delete the internal game files.
INSTRUCTIONS

echo "==> Creating ZIP archive..."
python - <<PY
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

package_dir = Path("${PACKAGE_DIR}")
archive_path = Path("${DIST_DIR}/${APP_NAME}-linux-x86_64.zip")

with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as archive:
    for file_path in package_dir.rglob("*"):
        if file_path.is_file():
            archive.write(
                file_path,
                file_path.relative_to(package_dir.parent),
            )
PY

echo "==> Build complete:"
echo "${DIST_DIR}/${APP_NAME}-linux-x86_64.zip"
