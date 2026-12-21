import unittest

from app import authenticate, create_database


class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.connection = create_database()

    def tearDown(self):
        self.connection.close()

    def test_accepts_the_demo_account(self):
        self.assertTrue(authenticate(self.connection, "student", "lab-password"))

    def test_rejects_an_incorrect_password(self):
        self.assertFalse(authenticate(self.connection, "student", "wrong-password"))

    def test_treats_quotes_in_username_as_data(self):
        self.connection.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("ana'lab", "lab-password"),
        )
        self.assertTrue(authenticate(self.connection, "ana'lab", "lab-password"))
        self.assertFalse(authenticate(self.connection, "ana'lab", "wrong-password"))


if __name__ == "__main__":
    unittest.main()
