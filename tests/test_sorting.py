import unittest
from calc.sorting import METHODS

class SortingTests(unittest.TestCase):
    def test_sorts(self):
        data_list = [
            [1],
            [1, 2, 3],
            [3, 2, 1],
            [4, -1, 4, 2, -1],
        ]
        for name, sort_fn in METHODS.items():
            for desc in (False, True):
                for src in data_list:
                    with self.subTest(method=name, desc=desc, arr=src):
                        arr = src[:]
                        ret = sort_fn(arr, desc)
                        self.assertIsNone(ret)
                        self.assertEqual(arr, sorted(src, reverse=desc))
