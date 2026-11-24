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

Requirements:
- 64-bit Linux
- A graphical desktop environment

To start:
1. Extract the complete ZIP archive.
2. Open a terminal in the extracted pacman directory.
3. Run: ./run.sh

Configuration:
The first launch copies config.json to:
$XDG_DATA_HOME/pacman/config.json

If XDG_DATA_HOME is not set, the location is:
~/.local/share/pacman/config.json

You can edit that file to change game settings.

High scores are stored in the same directory:
highscores.json

Do not move or delete the internal game files.
INSTRUCTIONS

echo "==> Creating ZIP archive..."
cd "$DIST_DIR"
zip -r "${APP_NAME}-linux-x86_64.zip" "$APP_NAME"

echo "==> Build complete:"
echo "${DIST_DIR}/${APP_NAME}-linux-x86_64.zip"
