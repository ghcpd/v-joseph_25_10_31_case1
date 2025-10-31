import unittest

from user_management import init_database, create_user, get_user


class TestUserManagement(unittest.TestCase):
    def setUp(self):
        init_database()

    def test_create_and_get_user(self):
        result = create_user("alice", "pwd", roles=["admin"])  # returns True
        self.assertTrue(result)
        user = get_user("alice")
        self.assertIsNotNone(user)
        self.assertEqual(user["roles"], ["admin"])
        self.assertEqual(user["password"], "pwd")

    def test_create_user_duplicate(self):
        create_user("bob", "pwd1")
        with self.assertRaises(ValueError):
            create_user("bob", "pwd2")

    def test_get_missing_user(self):
        self.assertIsNone(get_user("missing"))

    def test_roles_default(self):
        create_user("carol", "secret")
        user = get_user("carol")
        self.assertEqual(user["roles"], [])

    def test_missing_username_or_password(self):
        with self.assertRaises(ValueError):
            create_user("", "pass")
        with self.assertRaises(ValueError):
            create_user("dave", "")


if __name__ == '__main__':
    unittest.main()