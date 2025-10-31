# User Management System

Minimal in-memory user management utilities.

## Features
* Initialize an in-memory user store.
* Create users with username, password, and optional roles list.
* Retrieve user information as a dictionary.

## Requirements
* Python 3.8+
* No external dependencies

## Quick Start

```bash
python -m venv .venv
./.venv/Scripts/Activate.ps1  # On PowerShell (Windows)
pip install -r requirements.txt
```

Initialize and use:

```python
from user_management import init_database, create_user, get_user

init_database()
create_user("alice", "password123", roles=["admin"])
user = get_user("alice")
print(user)            # {'password': 'password123', 'roles': ['admin']}
print(user['roles'])   # ['admin']
```

## API

### init_database()
Resets the in-memory user store.

### create_user(username: str, password: str, roles: Optional[list] = None) -> bool
Creates a user. Raises ValueError if username missing, password missing, or user already exists. Returns True on success.

### get_user(username: str) -> dict | None
Returns user dict with keys: `password`, `roles`; or None if not found.

## Testing

Run included tests:

```bash
./run_tests.sh
```

## Notes
* The previous README mentioned a `UserManager` class, `.env` configuration, and `setup.py init`. These are not implemented; they were removed for accuracy.
* For persistence or environment-based configuration, extend the module accordingly.

## Future Improvements
* Replace dict storage with persistent DB.
* Introduce a User dataclass for attribute-style access.
* Add password hashing.
