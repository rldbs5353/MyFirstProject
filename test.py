import unittest

from lib.util import add


class AddTest(unittest.TestCase):
    def test_adds_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_adds_negative_numbers(self):
        self.assertEqual(add(-4, 1), -3)

    def test_zero_keeps_value(self):
        self.assertEqual(add(7, 0), 7)


if __name__ == "__main__":
    unittest.main()
