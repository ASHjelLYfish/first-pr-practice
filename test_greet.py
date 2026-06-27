import unittest

from greet import greet


class GreetTest(unittest.TestCase):
    def test_default_greeting(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_named_greeting(self):
        self.assertEqual(greet("Ashley"), "Hello, Ashley!")


if __name__ == "__main__":
    unittest.main()
