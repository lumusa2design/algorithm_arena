import itertools
import unittest
from numeric.knapsack import knapsack


class KnapsackTest(unittest.TestCase):
    def test_against_brute_force(self):
        for capacity in (0, 5, 15, 30):
            result = list(knapsack(capacity, 4))[-1]
            items = result['items']
            expected = max(sum(value for (weight, value), use in zip(items, flags) if use)
                           for flags in itertools.product((0, 1), repeat=len(items))
                           if sum(weight for (weight, value), use in zip(items, flags) if use) <= capacity)
            self.assertEqual(result['result'], expected)
