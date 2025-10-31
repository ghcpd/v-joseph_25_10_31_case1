import unittest

from user_management import init_database, create_user, get_user


class UserManagementTests(unittest.TestCase):
    def setUp(self):
        init_database()

    def test_create_user_with_roles(self):
        result = create_user("alice", "password123", roles=["admin", "staff"])
        self.assertTrue(result)
        user = get_user("alice")
        self.assertIsNotNone(user)
        self.assertEqual(user["roles"], ["admin", "staff"])
        self.assertIsInstance(user, dict)

    def test_get_user_missing_returns_none(self):
        self.assertIsNone(get_user("missing"))

    def test_create_user_requires_unique_username(self):
        create_user("bob", "secret")
        with self.assertRaises(ValueError):
            create_user("bob", "another")

    def test_create_user_requires_credentials(self):
        with self.assertRaises(ValueError):
            create_user("", "secret")
        with self.assertRaises(ValueError):
            create_user("charlie", "")


if __name__ == "__main__":
    unittest.main()
