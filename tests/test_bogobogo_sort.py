import random
import unittest
from sorting.bogobogo_sort import bogobogo_sort


class BogoBogoTest(unittest.TestCase):
    def test_small_input_and_limit(self):
        random.seed(3)
        values = [4, 1, 3, 2]
        steps = list(bogobogo_sort(values))
        self.assertEqual(values, [1, 2, 3, 4])
        self.assertFalse(any(step[0] == 'limit' for step in steps))
        self.assertEqual(list(bogobogo_sort([2, 1], 0))[-1][0], 'limit')
