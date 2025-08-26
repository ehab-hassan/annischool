import unittest

from app import add


class TestApp(unittest.TestCase):
    def test_add_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_strings(self):
        self.assertEqual(add("Hello ", "World"), "Hello World")

    def test_add_lists(self):
        self.assertEqual(add([1, 2], [3]), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
