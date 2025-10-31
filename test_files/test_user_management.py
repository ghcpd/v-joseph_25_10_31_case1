import unittest

from user_management import init_database, create_user, get_user


class TestUserManagement(unittest.TestCase):
    def setUp(self):
        init_database()

    def test_create_user_returns_true_and_persists_user(self):
        result = create_user("alice", "password123", roles=["admin"])
        self.assertTrue(result)
        stored = get_user("alice")
        self.assertIsNotNone(stored)
        self.assertEqual(stored["roles"], ["admin"])

    def test_get_user_returns_none_when_missing(self):
        self.assertIsNone(get_user("missing"))

    def test_create_user_requires_username(self):
        with self.assertRaises(ValueError):
            create_user("", "password123")


if __name__ == "__main__":
    unittest.main()
