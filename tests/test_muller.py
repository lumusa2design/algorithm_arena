import math
import unittest
from maths.root_finding.muller import Muller


class MullerTest(unittest.TestCase):
    def test_root_and_real_failure(self):
        result = list(Muller(lambda x: x*x - 2, 1, 2).run())[-1]
        self.assertAlmostEqual(result['root'], math.sqrt(2), places=4)
        self.assertFalse(list(Muller(lambda x: x*x + 1, -1, 1).run())[-1]['converged'])
