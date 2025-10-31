#!/usr/bin/env bash
set -euo pipefail

if [[ ! -d .venv ]]; then
  echo "Virtual environment not found. Run ./setup.sh first." >&2
  exit 1
fi

if [[ "${OSTYPE:-}" == msys* || "${OSTYPE:-}" == cygwin* || "${OSTYPE:-}" == win32* ]]; then
  source .venv/Scripts/activate
else
  source .venv/bin/activate
fi

python -m unittest discover -s test_files -p "test_*.py"
