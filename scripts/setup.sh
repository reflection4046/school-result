#!/usr/bin/env bash
set -euo pipefail

# Creates a Python venv in .venv, installs requirements, runs migrations and compiles messages.
# Usage: ./scripts/setup.sh

PYTHON=${PYTHON:-python3}
VENV_DIR=".venv"

echo "Using python: $PYTHON"

if [ ! -x "$PYTHON" ]; then
  echo "Error: $PYTHON not found. Install Python 3.8+ or set PYTHON env var." >&2
  exit 1
fi

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtualenv in $VENV_DIR..."
  $PYTHON -m venv "$VENV_DIR"
fi

# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

python -m pip install --upgrade pip
if [ -f requirements.txt ]; then
  echo "Installing requirements..."
  pip install -r requirements.txt
fi

echo "Running migrations..."
python manage.py migrate --noinput

# compile messages if locale exists
if [ -d locale ]; then
  echo "Compiling translations..."
  python manage.py compilemessages || true
fi

echo "Setup complete. Activate with: source $VENV_DIR/bin/activate" 
