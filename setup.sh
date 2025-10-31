#!/usr/bin/env bash
set -euo pipefail

if command -v python3 >/dev/null 2>&1; then
  PYTHON=python3
else
  PYTHON=python
fi

$PYTHON -m venv .venv

if [[ "${OSTYPE:-}" == msys* || "${OSTYPE:-}" == cygwin* || "${OSTYPE:-}" == win32* ]]; then
  source .venv/Scripts/activate
else
  source .venv/bin/activate
fi

pip install -r requirements.txt

python - <<'PY'
from user_management import init_database, create_user, get_user

init_database()

create_user("setup_check", "password123", roles=["admin"])

user = get_user("setup_check")
assert user is not None, "Verification failed: user not stored"
assert user["roles"] == ["admin"], "Verification failed: roles mismatch"
print("Verification OK")
PY
