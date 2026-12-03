import unittest
from calc.arrays import binary_search

class BinarySearchTests(unittest.TestCase):
    def test_existing_values(self):
        arr = [-20, -20, -1, 0, 8, 8, 8, 15]
        for val in (-20, -1, 0, 8, 15):
            with self.subTest(value=val):
                idx = binary_search(arr, val)
                self.assertIsNotNone(idx)
                self.assertEqual(arr[idx], val)

    def test_missing_values(self):
        arr = [-10, 0, 3, 9]
        for val in (-15, 1, 50):
            with self.subTest(value=val):
                self.assertIsNone(binary_search(arr, val))
        self.assertIsNone(binary_search([], 1))
