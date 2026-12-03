import unittest
from calc.arrays import shuffle

class ShuffleTests(unittest.TestCase):
    def test_shuffle_elements(self):
        src = [2, 2, -1, 5, 0]
        arr = src[:]
        out = shuffle(arr, seed=1)
        self.assertIsNone(out)
        self.assertEqual(len(arr), len(src))
        self.assertEqual(sorted(arr), sorted(src))

    def test_special_arrays(self):
        cases = [
            [],
            [15],
            [3, 3, 3, 3],
            [-4, 7, -4, 2, 7],
        ]
        for src in cases:
            with self.subTest(arr=src):
                arr = src[:]
                out = shuffle(arr, seed=5)
                self.assertIsNone(out)
                self.assertEqual(sorted(arr), sorted(src))

    def test_same_seed_repeats(self):
        src = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        a = src[:]
        b = src[:]
        shuffle(a, seed=1)
        shuffle(b, seed=1)
        self.assertEqual(a, b)
