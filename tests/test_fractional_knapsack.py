import unittest
from numeric.fractional_knapsack import fractional_knapsack
from numeric.knapsack import knapsack


class FractionalKnapsackTest(unittest.TestCase):
    def test_fractional_at_least_zero_one(self):
        for capacity in (0, 5, 15, 30):
            fractional = list(fractional_knapsack(capacity, 4))[-1]['result']
            discrete = list(knapsack(capacity, 4))[-1]['result']
            self.assertGreaterEqual(fractional + 1e-10, discrete)
