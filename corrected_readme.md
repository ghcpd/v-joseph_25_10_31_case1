# User Management System

A minimal in-memory helper for storing user credentials and roles. This guide walks you through setting up a virtual environment, installing requirements, and exercising the current function-based API.

## Prerequisites
- Python 3.8 or newer available on your PATH
- `pip` (bundled with modern Python installations)

## Quick Start (Recommended)
Run the automated setup script from the project root:
```bash
./setup.sh
```
The script creates `.venv`, installs requirements, and runs a short verification snippet.

## Manual Setup
1. Create and activate the virtual environment:
   ```bash
   python -m venv .venv
   # Unix/macOS
   source .venv/bin/activate
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies (none are required, but the command keeps the workflow consistent):
   ```bash
   pip install -r requirements.txt
   ```

## Using the API
`user_management.py` provides three functions: `init_database`, `create_user`, and `get_user`. The storage is in-memory and resets whenever the process restarts.

```python
from user_management import init_database, create_user, get_user

init_database()  # reset the in-memory store

create_user("alice", "password123", roles=["admin"])

user_info = get_user("alice")
if user_info:
    print(f"User: alice, Roles: {user_info['roles']}")
```

Notes:
- `create_user` returns `True` on success and raises `ValueError` if the username is missing or already present.
- `get_user` returns a dict with keys `password` and `roles`, or `None` when the username is unknown.

## Running Tests
After activating `.venv`, execute:
```bash
./run_tests.sh
```
This runs the unit tests located in `test_files/` and confirms user creation, retrieval, and validation logic.

## Next Steps
Extend `user_management.py` with persistent storage, password hashing, or environment-driven configuration as needed. Add accompanying documentation when new features are introduced.
