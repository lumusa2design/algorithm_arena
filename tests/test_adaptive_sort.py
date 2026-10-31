import unittest
from sorting.adaptive_sort import adaptive_sort


class AdaptiveSortTest(unittest.TestCase):
    def test_strategies_sort(self):
        for original in ([4, 1, 3, 1], [1, 100000, 200000], [10000, 0, 20000, -30000]):
            values = list(original)
            steps = list(adaptive_sort(values))
            self.assertTrue(steps[0][0].startswith('strategy_'))
            self.assertEqual(values, sorted(original))
