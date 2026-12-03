import unittest
from calc.selection import statistic

class StatisticTests(unittest.TestCase):
    def test_sample_array_ranks(self):
        arr = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(arr[:], 1, seed=1), 11)
        self.assertEqual(statistic(arr[:], 4, seed=1), 35)
        self.assertEqual(statistic(arr[:], 9, seed=1), 87)

    def test_preserves_elements(self):
        src = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        copy = src[:]
        res = statistic(copy, 4, seed=1)
        self.assertEqual(res, 35)
        self.assertEqual(sorted(copy), sorted(src))

    def test_ranks(self):
        arrays = [
            [1],
            [2, 1],
            [4, 2, 7, 1, 5],
            [-10, 0, -3, 8, 2],
            [1, 2, 3, 4],
            [4, 3, 2, 1],
            [5, 2, 2, 9],
            [6, 6, 6, 6],
        ]
        for base in arrays:
            expected = sorted(base)
            for k in range(1, len(base) + 1):
                with self.subTest(arr=base, k=k):
                    work = base[:]
                    got = statistic(work, k, seed=1)
                    self.assertEqual(got, expected[k - 1])
                    self.assertEqual(sorted(work), expected)

    def test_invalid_arguments(self):
        with self.assertRaises(ValueError):
            statistic([], 1, seed=1)

        for bad in [0, -1, -10, 4, 100, 1.5, True, False]:
            with self.subTest(k=bad):
                with self.assertRaises(ValueError):
                    statistic([10, 20, 30], bad, seed=1)
