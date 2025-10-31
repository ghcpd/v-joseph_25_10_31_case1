# User Management System - Setup Guide# User Management API Tutorial



Welcome to the User Management System! Follow this guide to get started.This tutorial shows how to create and query users.



## Prerequisites```python

- Python 3.8+from user_management import create_user, get_user

- pip package manager

# Create a new user

## Installationcreate_user("alice", "password123")



### Step 1: Install Dependencies# Retrieve and print user info

```bashprint(get_user("alice"))

pip install -r requirements.txt
```

### Step 2: Configure Environment
Create a `.env` file with the following settings:
```
DATABASE_URL=sqlite:///users.db
SECRET_KEY=your-secret-key-here
```

### Step 3: Initialize Database
```bash
python setup.py init
```

### Step 4: Run the Application
```python
from user_management import UserManager

# Initialize the manager
manager = UserManager()

# Create a new user
manager.create_user("alice", "password123", roles=["admin"])

# Query user information
user = manager.get_user("alice")
print(f"User: {user.username}, Roles: {user.roles}")
```

## Troubleshooting

If you encounter errors, make sure you've completed all setup steps in order.

## Next Steps

Once setup is complete, check out our [API Documentation](api_docs.md) for advanced usage.
