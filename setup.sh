#!/usr/bin/env bash
set -euo pipefail

python -m venv .venv

if [ -d ".venv/Scripts" ]; then
  # Windows or Git Bash
  source .venv/Scripts/activate
else
  # POSIX shells
  source .venv/bin/activate
fi

pip install -r requirements.txt

python - <<'PY'
from user_management import init_database, create_user, get_user
init_database()
create_user("setup_user", "setup_pass", roles=["viewer"])
user = get_user("setup_user")
assert user["roles"] == ["viewer"]
print("Setup verification passed:", user)
PY
