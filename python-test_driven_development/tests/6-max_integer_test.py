#!/usr/bin/python3
"""Unit tests for finding the largest member of a list."""
import unittest

max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Verify maximum selection for various lists and edge cases."""

    def test_empty(self):
        """Return None for an empty list or default argument."""
        self.assertIsNone(max_integer([]))
        self.assertIsNone(max_integer())

    def test_single(self):
        """Return the sole member of a one-element list."""
        self.assertEqual(max_integer([7]), 7)

    def test_max_positions(self):
        """Find maxima at the beginning, middle and end."""
        self.assertEqual(max_integer([9, 2, 1]), 9)
        self.assertEqual(max_integer([1, 9, 2]), 9)
        self.assertEqual(max_integer([1, 2, 9]), 9)

    def test_negative(self):
        """Find the largest negative value and mixed-sign maximum."""
        self.assertEqual(max_integer([-9, -2, -5]), -2)
        self.assertEqual(max_integer([-2, 0, -9]), 0)

    def test_duplicates(self):
        """Handle equal elements and repeated maxima."""
        self.assertEqual(max_integer([4, 4, 4]), 4)
        self.assertEqual(max_integer([8, 1, 8]), 8)

    def test_floats(self):
        """Compare compatible integer and floating-point values."""
        self.assertEqual(max_integer([1, 2.5, -3]), 2.5)

    def test_large_numbers(self):
        """Handle integers larger than typical machine word sizes."""
        self.assertEqual(max_integer([2**80, 2**100]), 2**100)

    def test_unchanged(self):
        """Do not modify the supplied list."""
        values = [3, 1, 2]
        self.assertEqual(max_integer(values), 3)
        self.assertEqual(values, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
