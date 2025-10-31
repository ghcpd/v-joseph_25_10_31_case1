# User Management System – Working Setup Guide

This guide walks you through creating an isolated Python environment, installing the project, initializing the in-memory store, and validating functionality with automated tests.

## ✅ Prerequisites
- Python 3.8 or newer available on your PATH
- `pip` package manager (bundled with Python)
- Bash-compatible shell (Git Bash, WSL, macOS, Linux). Windows users can run the commands inside Git Bash or adapt activation lines for PowerShell as shown below.

## 📦 Project Structure
```
.
├── user_management.py
├── setup.sh
├── run_tests.sh
├── requirements.txt
└── test_files/
    └── test_user_management.py
```

## 🚀 Quick Start
1. **Create and activate the virtual environment**
   ```bash
   python -m venv .venv
   # Bash / macOS / Linux
   source .venv/bin/activate
   # PowerShell alternative
   # .venv\Scripts\Activate.ps1
   ```

2. **Install dependencies** (none are required beyond the standard library, but keep the command for consistency):
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the in-memory database** using the helper provided by `user_management.py`:
   ```bash
   python - <<'PY'
   from user_management import init_database
   init_database()
   print("Database initialized.")
   PY
   ```

4. **Run the verification example** to create and read a user:
   ```bash
   python - <<'PY'
   from user_management import init_database, create_user, get_user

   init_database()
   create_user("alice", "password123", roles=["admin"])
   user = get_user("alice")
   print("Retrieved:", user)
   PY
   ```
   Expected output:
   ```
   Retrieved: {'password': 'password123', 'roles': ['admin']}
   ```

5. **(Optional) Environment variables**
   If you want to store configuration values, create a `.env` file. The current module does not read from `.env`, so treat these values as documentation or extend the module accordingly.

6. **Run automated tests** to confirm behavior:
   ```bash
   # Within the activated virtual environment
   python -m unittest discover -s test_files -p "test_*.py"
   ```
   Or simply execute the helper script:
   ```bash
   bash run_tests.sh
   ```

## 🧪 What the tests cover
- Successful creation and retrieval of users
- Role handling (supplied list and default empty list)
- Validation errors for missing credentials
- Behavior when querying a non-existent user

## 🔧 Scripts
- `setup.sh` automates environment creation, dependency installation, and a smoke test.
- `run_tests.sh` activates `.venv` and runs the unit test suite.

## 📚 Next Steps
- Extend `user_management.py` with persistence if needed.
- If you add configuration handling or API documentation, include matching files and update this guide so every referenced asset exists.

## ❓ Troubleshooting
- **Virtual environment activation fails:** Confirm you are using a shell that matches the activation command (Bash vs. PowerShell).
- **Import errors inside scripts:** Ensure `.venv` is activated so Python resolves the local package correctly.
- **State bleeding between runs:** Call `init_database()` before tests or scripts to reset the in-memory store.
