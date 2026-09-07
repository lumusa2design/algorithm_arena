import unittest
from numeric.greedy_change import greedy_change


class GreedyChangeTest(unittest.TestCase):
    def test_change(self):
        self.assertEqual(list(greedy_change(388))[-1]['result'], [200, 100, 50, 20, 10, 5, 2, 1])
        self.assertEqual(list(greedy_change(0))[-1]['result'], [])
