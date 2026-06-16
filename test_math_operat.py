import unittest
from math_operat import my_math


class TestMath(unittest.TestCase):

    def test_positive(self):
        self.assertEqual(my_math(5, 3), 8)

    def test_negative_float(self):
        self.assertEqual(my_math(-2.5, 1.5), -1.0)


if __name__ == "__main__":
    unittest.main()