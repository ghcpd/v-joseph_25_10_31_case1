# User Management Helper

This repository offers a minimal in-memory helper for creating and reading user records. Follow this guide to reproduce the working setup and run a quick smoke test.

## Prerequisites

- Python 3.8 or later
- `pip`
- Optional: Bash or PowerShell for the provided helper scripts

## 1. Create and activate the virtual environment

```bash
# from the project root
python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
```

## 2. Install dependencies

The project has no external dependencies. An empty `requirements.txt` is provided so the standard installation command succeeds:

```bash
pip install -r requirements.txt
```

## 3. Initialize the in-memory database

The helper keeps data in memory only. Call `init_database()` once per process to clear any existing state.

```python
from user_management import init_database

init_database()
```

## 4. Run the example

Create a file such as `example.py` with the following code:

```python
from user_management import init_database, create_user, get_user

init_database()
create_user("alice", "password123", roles=["admin"])
user = get_user("alice")

if user is None:
    raise RuntimeError("Expected user to exist")

print(f"User: alice, Roles: {', '.join(user['roles']) or 'none'}")
print(f"Password stored as: {user['password']}")
```

Run it with:

```bash
python example.py
```

Expected output:

```
User: alice, Roles: admin
Password stored as: password123
```

## 5. Run automated tests

Use the supplied script to activate the environment and execute the tests:

```bash
./run_tests.sh
```

## Additional Notes

- The helper does not persist data; restart the process or call `init_database()` to clear state.
- Environment variables are not required for the basic sample, so no `.env` file is needed.
- Refer to `user_management.py` for the available functions (`init_database`, `create_user`, `get_user`).
