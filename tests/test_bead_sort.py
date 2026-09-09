import unittest
from sorting.bead_sort import bead_sort


class BeadSortTest(unittest.TestCase):
    def test_sort_and_invalid(self):
        for values in ([], [0, 0], [5, 1, 3, 1, 0]):
            expected = sorted(values)
            list(bead_sort(values))
            self.assertEqual(values, expected)
        with self.assertRaises(ValueError):
            list(bead_sort([-1, 2]))
