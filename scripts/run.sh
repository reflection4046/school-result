#!/usr/bin/env bash
set -euo pipefail

VENV_DIR=".venv"
HOST=${1:-127.0.0.1}
PORT=${2:-8000}

if [ -d "$VENV_DIR" ]; then
  # shellcheck disable=SC1091
  source "$VENV_DIR/bin/activate"
else
  echo "Virtualenv not found. Run ./scripts/setup.sh first." >&2
  exit 1
fi

python manage.py runserver "$HOST:$PORT"
