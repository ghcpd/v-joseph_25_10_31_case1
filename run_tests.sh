#!/usr/bin/env bash
set -euo pipefail

if [ -d ".venv/Scripts" ]; then
  source .venv/Scripts/activate
else
  source .venv/bin/activate
fi

python -m unittest discover -s test_files -p "test_*.py"
