import unittest
from sorting.adaptive_sort import adaptive_sort, choose_strategy


class AdaptiveSortTest(unittest.TestCase):
    def test_strategy_choice(self):
        self.assertEqual(choose_strategy(1000001, 0, 0.5, False)[0], 'parallel')
        self.assertEqual(choose_strategy(50, 0, 0.5, True)[0], 'counting')
        self.assertEqual(choose_strategy(50, 0, 0, False)[0], 'natural')

    def test_strategies_sort(self):
        for original in ([4, 1, 3, 1], [1, 100000, 200000], [10000, 0, 20000, -30000]):
            values = list(original)
            steps = list(adaptive_sort(values))
            self.assertTrue(steps[0][0].startswith('strategy_'))
            self.assertEqual(values, sorted(original))
