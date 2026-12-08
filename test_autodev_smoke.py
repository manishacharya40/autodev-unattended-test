import unittest

from autodev_smoke import add, subtract


class TestAdd(unittest.TestCase):
    def test_positive_operands(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(10, 25), 35)

    def test_negative_operands(self):
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-10, -25), -35)
        self.assertEqual(add(-2, 3), 1)
        self.assertEqual(add(2, -3), -1)

    def test_zero_operands(self):
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(0, 3), 3)
        self.assertEqual(add(3, 0), 3)
        self.assertEqual(add(0, -3), -3)
        self.assertEqual(add(-3, 0), -3)


class TestSubtract(unittest.TestCase):
    def test_subtraction(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(0, 0), 0)

    def test_negative_results(self):
        self.assertEqual(subtract(3, 5), -2)
        self.assertEqual(subtract(3, 10), -7)
        self.assertEqual(subtract(-3, 5), -8)

    def test_reversed_operands(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)
        self.assertEqual(subtract(3, 5), -subtract(5, 3))
        self.assertNotEqual(subtract(5, 3), subtract(3, 5))


if __name__ == "__main__":
    unittest.main()
