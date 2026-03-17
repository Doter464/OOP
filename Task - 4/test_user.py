import unittest
from datetime import datetime
from main import User, UserService, UserUtil


class TestUser(unittest.TestCase):

    def test_age(self):
        user = User(1, "Ali", "Khan", datetime(2000, 1, 1))
        self.assertTrue(user.get_age() > 0)

    def test_details(self):
        user = User(1, "Ali", "Khan", datetime(2000, 1, 1))
        self.assertIn("Ali", user.get_details())


class TestUserService(unittest.TestCase):

    def test_add_user(self):
        user = User(2, "John", "Doe", datetime(1990, 1, 1))
        UserService.add_user(user)
        self.assertEqual(UserService.find_user(2), user)

    def test_delete_user(self):
        user = User(3, "Jane", "Doe", datetime(1995, 1, 1))
        UserService.add_user(user)
        UserService.delete_user(3)
        self.assertIsNone(UserService.find_user(3))


class TestUserUtil(unittest.TestCase):

    def test_email(self):
        email = UserUtil.generate_email("John", "Doe", "gmail.com")
        self.assertEqual(email, "john.doe@gmail.com")

    def test_password(self):
        password = "Strong1!"
        self.assertTrue(UserUtil.is_strong_password(password))


if __name__ == "__main__":
    unittest.main()