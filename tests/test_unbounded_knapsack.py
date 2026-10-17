import unittest
from numeric.knapsack import knapsack
from numeric.unbounded_knapsack import unbounded_knapsack


class UnboundedKnapsackTest(unittest.TestCase):
    def test_at_least_zero_one(self):
        for capacity in (0, 5, 15, 30):
            actual = list(unbounded_knapsack(capacity, 4))[-1]['result']
            baseline = list(knapsack(capacity, 4))[-1]['result']
            self.assertGreaterEqual(actual, baseline)
