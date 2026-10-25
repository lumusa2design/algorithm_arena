import unittest
from numeric.nash import nash


class NashTest(unittest.TestCase):
    def test_pure_equilibria(self):
        self.assertEqual(list(nash(0, 0))[-1]['result'], [(1, 1)])
        self.assertEqual(list(nash(0, 1))[-1]['result'], [(0, 0), (1, 1)])
