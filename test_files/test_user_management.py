"""
Unit tests for user_management module.

This test suite validates:
- User creation with and without roles
- User retrieval
- Error handling for invalid inputs
- Dictionary return type verification
- Database initialization

Tests are designed to work with user_management.py as-is,
without requiring any modifications to the source module.
"""

import sys
import os

# Add parent directory to path to import user_management
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from user_management import create_user, get_user, init_database


class TestUserCreation:
    """Test cases for user creation functionality."""
    
    def setup_method(self):
        """Reset database before each test."""
        init_database()
    
    def test_create_user_basic(self):
        """Test creating a basic user without roles."""
        result = create_user("alice", "password123")
        assert result == True, "create_user should return True on success"
    
    def test_create_user_with_roles(self):
        """Test creating a user with roles."""
        result = create_user("bob", "password456", roles=["admin", "moderator"])
        assert result == True, "create_user should return True on success"
        
        user = get_user("bob")
        assert user is not None, "User should exist"
        assert user['roles'] == ["admin", "moderator"], "Roles should match input"
    
    def test_create_user_with_empty_roles_list(self):
        """Test creating a user with explicitly empty roles list."""
        result = create_user("charlie", "password789", roles=[])
        assert result == True, "create_user should return True on success"
        
        user = get_user("charlie")
        assert user['roles'] == [], "Roles should be empty list"
    
    def test_create_user_roles_default_to_empty(self):
        """Test that roles default to empty list when not provided."""
        create_user("dave", "password000")
        user = get_user("dave")
        
        assert user is not None, "User should exist"
        assert user['roles'] == [], "Roles should default to empty list"
        assert isinstance(user['roles'], list), "Roles should be a list"
    
    def test_create_multiple_users(self):
        """Test creating multiple different users."""
        create_user("user1", "pass1")
        create_user("user2", "pass2", roles=["admin"])
        create_user("user3", "pass3", roles=["user", "guest"])
        
        assert get_user("user1") is not None
        assert get_user("user2") is not None
        assert get_user("user3") is not None
        assert len(get_user("user3")['roles']) == 2


class TestUserRetrieval:
    """Test cases for user retrieval functionality."""
    
    def setup_method(self):
        """Reset database and create test users."""
        init_database()
        create_user("testuser", "testpass", roles=["tester"])
    
    def test_get_existing_user(self):
        """Test retrieving an existing user."""
        user = get_user("testuser")
        
        assert user is not None, "User should exist"
        assert isinstance(user, dict), "Should return a dictionary"
    
    def test_get_user_returns_dict(self):
        """Test that get_user returns a dictionary with correct structure."""
        user = get_user("testuser")
        
        assert isinstance(user, dict), "Return value should be dict"
        assert 'password' in user, "Dict should contain 'password' key"
        assert 'roles' in user, "Dict should contain 'roles' key"
        assert user['password'] == "testpass", "Password should match"
        assert user['roles'] == ["tester"], "Roles should match"
    
    def test_get_user_does_not_include_username(self):
        """Test that returned dict does NOT include username key."""
        user = get_user("testuser")
        
        assert 'username' not in user, "Username should NOT be in returned dict"
        # This is by design - username is the key, not in the value
    
    def test_get_nonexistent_user(self):
        """Test retrieving a user that doesn't exist."""
        user = get_user("nonexistent")
        
        assert user is None, "Non-existent user should return None"
    
    def test_get_user_after_creation(self):
        """Test that newly created user can be retrieved immediately."""
        create_user("newuser", "newpass", roles=["new"])
        user = get_user("newuser")
        
        assert user is not None, "Newly created user should be retrievable"
        assert user['password'] == "newpass"
        assert user['roles'] == ["new"]


class TestRolesHandling:
    """Test cases specifically for roles parameter and behavior."""
    
    def setup_method(self):
        """Reset database before each test."""
        init_database()
    
    def test_roles_stored_as_list(self):
        """Test that roles are always stored as a list."""
        create_user("user1", "pass", roles=["admin"])
        user = get_user("user1")
        
        assert isinstance(user['roles'], list), "Roles should be a list"
    
    def test_multiple_roles(self):
        """Test user with multiple roles."""
        roles = ["admin", "moderator", "user", "guest"]
        create_user("multiuser", "pass", roles=roles)
        user = get_user("multiuser")
        
        assert user['roles'] == roles, "All roles should be preserved"
        assert len(user['roles']) == 4, "Should have 4 roles"
    
    def test_single_role(self):
        """Test user with single role."""
        create_user("singleuser", "pass", roles=["admin"])
        user = get_user("singleuser")
        
        assert user['roles'] == ["admin"], "Single role should be in a list"
    
    def test_none_roles_becomes_empty_list(self):
        """Test that None roles parameter becomes empty list."""
        create_user("noroleuser", "pass", roles=None)
        user = get_user("noroleuser")
        
        assert user['roles'] == [], "None should become empty list"
        assert isinstance(user['roles'], list), "Should be a list, not None"
    
    def test_roles_with_duplicates(self):
        """Test that duplicate roles are preserved (not de-duplicated)."""
        create_user("dupuser", "pass", roles=["admin", "admin", "user"])
        user = get_user("dupuser")
        
        # The function doesn't de-duplicate, so duplicates are preserved
        assert user['roles'] == ["admin", "admin", "user"]


class TestErrorHandling:
    """Test cases for error conditions and validation."""
    
    def setup_method(self):
        """Reset database before each test."""
        init_database()
    
    def test_duplicate_user_raises_error(self):
        """Test that creating duplicate user raises ValueError."""
        create_user("alice", "password123")
        
        with pytest.raises(ValueError) as exc_info:
            create_user("alice", "different_password")
        
        assert "already exists" in str(exc_info.value).lower(), \
            "Error message should mention user already exists"
    
    def test_empty_username_raises_error(self):
        """Test that empty username raises ValueError."""
        with pytest.raises(ValueError) as exc_info:
            create_user("", "password123")
        
        assert "required" in str(exc_info.value).lower(), \
            "Error message should mention required field"
    
    def test_empty_password_raises_error(self):
        """Test that empty password raises ValueError."""
        with pytest.raises(ValueError) as exc_info:
            create_user("alice", "")
        
        assert "required" in str(exc_info.value).lower(), \
            "Error message should mention required field"
    
    def test_both_empty_raises_error(self):
        """Test that both empty username and password raises ValueError."""
        with pytest.raises(ValueError) as exc_info:
            create_user("", "")
        
        assert "required" in str(exc_info.value).lower()
    
    def test_whitespace_username_is_valid(self):
        """Test that whitespace-only username is technically valid (truthy)."""
        # The validation checks "if not username", which is False for non-empty strings
        result = create_user(" ", "password")
        assert result == True, "Whitespace username is truthy and should be accepted"
    
    def test_whitespace_password_is_valid(self):
        """Test that whitespace-only password is technically valid (truthy)."""
        result = create_user("user", " ")
        assert result == True, "Whitespace password is truthy and should be accepted"


class TestDatabaseInitialization:
    """Test cases for database initialization functionality."""
    
    def test_init_database_clears_users(self):
        """Test that init_database removes all users."""
        create_user("user1", "pass1")
        create_user("user2", "pass2")
        
        # Verify users exist
        assert get_user("user1") is not None
        assert get_user("user2") is not None
        
        # Initialize (clear) database
        init_database()
        
        # Verify users are gone
        assert get_user("user1") is None, "user1 should be removed"
        assert get_user("user2") is None, "user2 should be removed"
    
    def test_init_database_allows_recreation(self):
        """Test that users can be recreated after database initialization."""
        create_user("alice", "pass1")
        init_database()
        
        # Should be able to create user with same name again
        result = create_user("alice", "pass2")
        assert result == True, "Should be able to recreate user after init"
        
        user = get_user("alice")
        assert user['password'] == "pass2", "New password should be stored"
    
    def test_init_database_multiple_times(self):
        """Test that init_database can be called multiple times safely."""
        init_database()
        init_database()
        init_database()
        
        # Should not raise any errors
        create_user("test", "test")
        assert get_user("test") is not None


class TestReturnTypes:
    """Test cases to verify exact return types match expectations."""
    
    def setup_method(self):
        """Reset database before each test."""
        init_database()
    
    def test_create_user_returns_bool(self):
        """Test that create_user returns boolean True."""
        result = create_user("user", "pass")
        
        assert isinstance(result, bool), "Should return bool"
        assert result is True, "Should return True specifically"
    
    def test_get_user_returns_dict_or_none(self):
        """Test that get_user returns dict or None only."""
        create_user("exists", "pass")
        
        existing = get_user("exists")
        nonexisting = get_user("doesnotexist")
        
        assert isinstance(existing, dict) or existing is None, \
            "Should return dict or None"
        assert isinstance(nonexisting, type(None)) or isinstance(nonexisting, dict), \
            "Should return dict or None"
        assert existing is not None, "Existing user should return dict"
        assert nonexisting is None, "Non-existing user should return None"
    
    def test_get_user_dict_has_correct_types(self):
        """Test that returned dictionary values have correct types."""
        create_user("user", "pass", roles=["admin"])
        user = get_user("user")
        
        assert isinstance(user['password'], str), "Password should be string"
        assert isinstance(user['roles'], list), "Roles should be list"
        assert all(isinstance(role, str) for role in user['roles']), \
            "All roles should be strings"


class TestEdgeCases:
    """Test cases for edge cases and unusual inputs."""
    
    def setup_method(self):
        """Reset database before each test."""
        init_database()
    
    def test_very_long_username(self):
        """Test creating user with very long username."""
        long_name = "a" * 1000
        result = create_user(long_name, "password")
        assert result == True
        
        user = get_user(long_name)
        assert user is not None
    
    def test_very_long_password(self):
        """Test creating user with very long password."""
        long_pass = "x" * 10000
        result = create_user("user", long_pass)
        assert result == True
        
        user = get_user("user")
        assert user['password'] == long_pass
    
    def test_unicode_username(self):
        """Test creating user with unicode characters."""
        result = create_user("用户", "password")
        assert result == True
        
        user = get_user("用户")
        assert user is not None
    
    def test_special_characters_in_username(self):
        """Test usernames with special characters."""
        special_names = ["user@example.com", "user-name", "user_name", "user.name"]
        
        for name in special_names:
            create_user(name, "password")
            user = get_user(name)
            assert user is not None, f"Should handle username: {name}"
    
    def test_case_sensitive_usernames(self):
        """Test that usernames are case-sensitive."""
        create_user("Alice", "pass1")
        create_user("alice", "pass2")
        
        user1 = get_user("Alice")
        user2 = get_user("alice")
        
        assert user1 is not None
        assert user2 is not None
        assert user1['password'] == "pass1"
        assert user2['password'] == "pass2"
        # They are different users
    
    def test_many_roles(self):
        """Test user with many roles."""
        many_roles = [f"role_{i}" for i in range(100)]
        create_user("manyrolesuser", "pass", roles=many_roles)
        
        user = get_user("manyrolesuser")
        assert len(user['roles']) == 100
        assert user['roles'] == many_roles


# Test runner configuration
if __name__ == "__main__":
    # Run with pytest if available, otherwise provide helpful message
    import subprocess
    
    try:
        result = subprocess.run(
            ["python", "-m", "pytest", __file__, "-v"],
            capture_output=False
        )
        sys.exit(result.returncode)
    except FileNotFoundError:
        print("pytest not found. Install it with: pip install pytest")
        print("Or run: python -m pytest test_user_management.py -v")
        sys.exit(1)
