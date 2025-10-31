# User Management System - Setup Guide

Welcome to the User Management System! This guide will help you get started with creating and managing users using a simple in-memory user database.

## Overview

The User Management System provides a lightweight, in-memory user storage solution with the following features:
- Create users with username, password, and optional roles
- Retrieve user information
- Simple function-based API (no classes required)

**Note:** This implementation uses in-memory storage. Data will be lost when the program terminates.

## Prerequisites

- Python 3.8 or higher
- A Python virtual environment (recommended)

## Installation

### Step 1: Create and Activate Virtual Environment

**On Windows (PowerShell):**
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**On Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2: Verify Installation

No external dependencies are required. The `user_management.py` module uses only Python standard library.

To verify your setup is working, you can run:
```bash
python -c "from user_management import create_user, get_user; print('Import successful!')"
```

## Quick Start

Here's a simple example to get you started:

```python
from user_management import create_user, get_user

# Create a new user
create_user("alice", "password123")

# Retrieve and print user info
user = get_user("alice")
print(f"User data: {user}")
# Output: {'password': 'password123', 'roles': []}
```

## Usage Examples

### Creating Users

```python
from user_management import create_user

# Create a basic user
create_user("bob", "securepass456")

# Create a user with roles
create_user("admin_user", "adminpass789", roles=["admin", "moderator"])
```

### Retrieving Users

```python
from user_management import get_user

# Get user information
user = get_user("alice")

if user:
    print(f"Password: {user['password']}")
    print(f"Roles: {user['roles']}")
else:
    print("User not found")
```

**Note:** The `get_user()` function returns a dictionary with keys `password` and `roles`. It returns `None` if the user doesn't exist.

### Working with Roles

```python
from user_management import create_user, get_user

# Create users with different roles
create_user("moderator", "modpass", roles=["moderator"])
create_user("superadmin", "superpass", roles=["admin", "moderator", "user"])

# Check user roles
user = get_user("superadmin")
if user and "admin" in user['roles']:
    print("User has admin privileges")
```

### Error Handling

The module raises `ValueError` exceptions for invalid operations. Always use try-except blocks for robust code:

```python
from user_management import create_user, get_user

# Handle missing user
user = get_user("nonexistent")
if user is None:
    print("User not found")

# Handle duplicate user creation
try:
    create_user("alice", "newpassword")
except ValueError as e:
    print(f"Error creating user: {e}")
    # Output: Error creating user: User already exists

# Handle invalid input
try:
    create_user("", "password")
except ValueError as e:
    print(f"Error: {e}")
    # Output: Error: Username and password required
```

### Resetting the Database

If you need to clear all users and start fresh:

```python
from user_management import init_database

# Clear all users
init_database()
print("Database reset complete")
```

## API Reference

### `create_user(username: str, password: str, roles=None) -> bool`

Creates a new user in the system.

**Parameters:**
- `username` (str): The username (must be non-empty and unique)
- `password` (str): The user's password (must be non-empty)
- `roles` (list, optional): List of role strings. Defaults to empty list if not provided.

**Returns:**
- `True` if user was created successfully

**Raises:**
- `ValueError`: If username or password is empty, or if user already exists

**Example:**
```python
create_user("john", "mypassword", roles=["user", "editor"])
```

### `get_user(username: str) -> dict | None`

Retrieves user information.

**Parameters:**
- `username` (str): The username to look up

**Returns:**
- Dictionary with keys `password` and `roles` if user exists
- `None` if user doesn't exist

**Example:**
```python
user = get_user("john")
if user:
    print(user['roles'])  # ['user', 'editor']
```

### `init_database() -> None`

Clears all users from the database.

**Parameters:**
- None

**Returns:**
- None

**Example:**
```python
init_database()  # All users deleted
```

## Complete Working Example

Here's a complete example demonstrating all features:

```python
from user_management import create_user, get_user, init_database

# Initialize fresh database
init_database()

# Create multiple users
create_user("alice", "alice123", roles=["admin"])
create_user("bob", "bob456", roles=["user"])
create_user("charlie", "charlie789")

# Retrieve and display users
for username in ["alice", "bob", "charlie", "nonexistent"]:
    user = get_user(username)
    if user:
        roles_str = ", ".join(user['roles']) if user['roles'] else "none"
        print(f"{username}: roles = {roles_str}")
    else:
        print(f"{username}: not found")

# Handle errors gracefully
try:
    create_user("alice", "newpass")  # Duplicate
except ValueError as e:
    print(f"Cannot create duplicate: {e}")

try:
    create_user("", "password")  # Invalid
except ValueError as e:
    print(f"Invalid input: {e}")
```

**Expected Output:**
```
alice: roles = admin
bob: roles = user
charlie: roles = none
nonexistent: not found
Cannot create duplicate: User already exists
Invalid input: Username and password required
```

## Troubleshooting

### ImportError: No module named 'user_management'

**Solution:** Make sure you're in the correct directory containing `user_management.py` and your virtual environment is activated.

### ValueError: User already exists

**Solution:** Each username must be unique. Either use a different username or reset the database with `init_database()`.

### User data not persisting

**Expected behavior:** This is an in-memory implementation. All data is lost when your Python program terminates. This is by design for this simple implementation.

## Best Practices

1. **Always check for None**: When using `get_user()`, always check if the return value is `None` before accessing dictionary keys.

2. **Use error handling**: Wrap `create_user()` calls in try-except blocks to handle duplicate users and invalid input gracefully.

3. **Validate roles**: The system doesn't validate role values. Implement your own validation if needed:
   ```python
   valid_roles = {"admin", "moderator", "user"}
   user_roles = ["admin", "editor"]
   
   if all(role in valid_roles for role in user_roles):
       create_user("username", "password", roles=user_roles)
   else:
       print("Invalid roles provided")
   ```

4. **Don't store passwords in plain text**: This example stores passwords as-is for simplicity. In production, always hash passwords using libraries like `bcrypt` or `passlib`.

## Limitations

- **In-memory only**: No persistent storage. Data is lost when the program ends.
- **No password hashing**: Passwords are stored in plain text.
- **No concurrency safety**: Not thread-safe for multi-threaded applications.
- **No user deletion**: No built-in function to delete individual users (use `init_database()` to clear all).
- **Username not in return value**: `get_user()` doesn't include the username in the returned dictionary.

## Next Steps

Now that you understand the basics, consider:

1. **Adding persistence**: Implement file-based or database storage
2. **Password security**: Add password hashing using `hashlib` or `bcrypt`
3. **Additional features**: User deletion, password updates, role management
4. **Testing**: Write unit tests for your user management code (see `test_files/` directory)

For a working test suite, see `test_files/test_user_management.py`.

## Running Tests

To run the included test suite:

```bash
# Activate virtual environment first
.\.venv\Scripts\Activate.ps1  # Windows
# or
source .venv/bin/activate  # Linux/Mac

# Run tests
python -m pytest test_files/test_user_management.py -v
```

Or use the provided script:

```bash
bash run_tests.sh  # Linux/Mac/Git Bash
# or
.\run_tests.sh  # PowerShell with Git Bash
```

## Support

If you encounter any issues not covered in this guide, please:
1. Check that you're using Python 3.8 or higher
2. Verify your virtual environment is activated
3. Ensure `user_management.py` is in your current directory
4. Review the error handling examples above

---

*Last updated: October 31, 2025*
