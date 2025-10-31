users_db = {}

def init_database():
    """Initialize user database."""
    global users_db
    users_db = {}

def create_user(username: str, password: str, roles=None):
    """Create a new user."""
    if not username or not password:
        raise ValueError("Username and password required")
    if username in users_db:
        raise ValueError("User already exists")
    users_db[username] = {"password": password, "roles": roles or []}
    return True

def get_user(username: str):
    """Return user info dict or None."""
    return users_db.get(username)
