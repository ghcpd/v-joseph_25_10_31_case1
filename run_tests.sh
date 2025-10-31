#!/usr/bin/env bash
set -euo pipefail

if [ ! -d .venv ]; then
  echo ".venv not found. Run ./setup.sh first." >&2
  exit 1
fi

if [ -f "./.venv/Scripts/activate" ]; then
  . ./.venv/Scripts/activate
elif [ -f "./.venv/bin/activate" ]; then
  . ./.venv/bin/activate
fi

python -m unittest discover -s test_files -p 'test_*.py' -v