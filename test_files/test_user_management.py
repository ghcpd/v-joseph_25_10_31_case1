import unittest

from user_management import init_database, create_user, get_user


class TestUserManagement(unittest.TestCase):
    def setUp(self):
        init_database()

    def test_create_and_get_user(self):
        result = create_user("alice", "secret", roles=["admin", "editor"])
        self.assertTrue(result)
        user = get_user("alice")
        self.assertIsNotNone(user)
        self.assertIsInstance(user, dict)
        self.assertEqual(user["password"], "secret")
        self.assertEqual(user["roles"], ["admin", "editor"])

    def test_roles_default_list(self):
        create_user("bob", "password")
        user = get_user("bob")
        self.assertEqual(user["roles"], [])

    def test_missing_username_or_password_raises(self):
        with self.assertRaises(ValueError) as ctx:
            create_user("", "password")
        self.assertIn("Username and password required", str(ctx.exception))
        with self.assertRaises(ValueError):
            create_user("charlie", "")

    def test_get_missing_user_returns_none(self):
        user = get_user("nope")
        self.assertIsNone(user)


if __name__ == "__main__":
    unittest.main()
