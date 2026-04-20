#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$ROOT/venv"
PYTHON="$VENV_DIR/bin/python"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required but not installed."
  exit 1
fi

create_venv() {
  echo "Creating Python virtual environment in $VENV_DIR"
  python3 -m venv "$VENV_DIR"
}

if [ ! -d "$VENV_DIR" ]; then
  create_venv
fi

if [ ! -x "$PYTHON" ] || ! "$PYTHON" --version >/dev/null 2>&1; then
  echo "Existing virtual environment is invalid or incompatible. Recreating venv..."
  rm -rf "$VENV_DIR"
  create_venv
fi

echo "Activating virtual environment..."
# shellcheck source=/dev/null
source "$VENV_DIR/bin/activate"

if [ -f "$ROOT/requirements.txt" ]; then
  echo "Installing requirements from requirements.txt..."
  "$PYTHON" -m pip install -r "$ROOT/requirements.txt"
fi

echo "Running main.py"
exec "$PYTHON" "$ROOT/main.py"
