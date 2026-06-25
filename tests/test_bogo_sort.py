import random
import unittest
from sorting.bogo_sort import bogo_sort


class BogoSortTest(unittest.TestCase):
    def test_sorts_small_list(self):
        random.seed(17)
        values = [4, 1, 3, 2]
        events = list(bogo_sort(values))
        self.assertEqual(values, [1, 2, 3, 4])
        self.assertNotEqual(events[-1][0], 'limit')

    def test_attempt_limit(self):
        self.assertEqual(list(bogo_sort([2, 1], max_attempts=0))[-1][0], 'limit')
