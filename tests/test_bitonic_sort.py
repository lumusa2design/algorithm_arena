import unittest
from sorting.bitonic_sort import bitonic_sort


class BitonicSortTest(unittest.TestCase):
    def test_power_of_two(self):
        for values in ([3, 1, 2, 1], list(range(32, 0, -1))):
            expected = sorted(values)
            list(bitonic_sort(values))
            self.assertEqual(values, expected)

    def test_other_sizes_rejected(self):
        with self.assertRaises(ValueError):
            list(bitonic_sort([1, 2, 3]))
