import unittest
from sorting.parallel_sort import parallel_sort


class ParallelSortTest(unittest.TestCase):
    def test_merge_and_empty(self):
        values = [5, -1, 4, 4, 0, 9, 2]
        list(parallel_sort(values))
        self.assertEqual(values, [-1, 0, 2, 4, 4, 5, 9])
        self.assertEqual(list(parallel_sort([])), [])
