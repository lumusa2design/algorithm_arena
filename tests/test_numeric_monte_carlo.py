import unittest
from numeric.monte_carlo import monte_carlo


class MonteCarloTest(unittest.TestCase):
    def test_seed_and_zero(self):
        result = list(monte_carlo(40, 17))[-1]
        self.assertEqual(len(result['points']), 40)
        self.assertEqual(result['result'], 4 * sum(point[2] for point in result['points']) / 40)
        self.assertIsNone(list(monte_carlo(0, 0))[-1]['result'])
