#!/usr/bin/env bash
set -euo pipefail

python -m venv .venv
if [ -f "./.venv/Scripts/activate" ]; then
  # POSIX shell inside Windows environment (Git Bash / WSL) might not use this branch
  . ./.venv/Scripts/activate
elif [ -f "./.venv/bin/activate" ]; then
  . ./.venv/bin/activate
fi

pip install -r requirements.txt

python - <<'PY'
from user_management import init_database, create_user, get_user
init_database()
create_user("alice","password123", roles=["admin"])
u = get_user("alice")
assert u and u['roles']==['admin']
print("Verification passed: ", u)
PY

echo "Setup complete."