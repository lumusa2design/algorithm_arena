import math
import unittest
from numeric.taylor import taylor


class TaylorTest(unittest.TestCase):
    def test_exp_approximation(self):
        self.assertAlmostEqual(list(taylor(12, 1))[-1]['result'], math.e, places=7)
        self.assertEqual(list(taylor(0, 2))[-1]['result'], 0)
