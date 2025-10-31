#!/usr/bin/env bash
set -euo pipefail

if command -v python >/dev/null 2>&1; then
    BASE_PY="python"
elif command -v python3 >/dev/null 2>&1; then
    BASE_PY="python3"
elif command -v py >/dev/null 2>&1; then
    BASE_PY="py -3"
else
    echo "Unable to locate a Python interpreter." >&2
    exit 1
fi

if [ ! -d ".venv" ]; then
    eval "$BASE_PY -m venv .venv"
fi

if [ -x ".venv/Scripts/python.exe" ]; then
    VENV_PY=".venv/Scripts/python.exe"
elif [ -x ".venv/Scripts/python" ]; then
    VENV_PY=".venv/Scripts/python"
elif [ -x ".venv/bin/python" ]; then
    VENV_PY=".venv/bin/python"
else
    echo "Unable to locate the virtualenv python interpreter." >&2
    exit 1
fi

"$VENV_PY" -m pip install -r requirements.txt >/dev/null

"$VENV_PY" -m unittest discover -s test_files -p "test_*.py"
