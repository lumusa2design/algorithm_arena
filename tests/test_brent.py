import math
import unittest
from maths.root_finding.brent import Brent
from maths.root_finding.bisection import Bisection


class BrentTest(unittest.TestCase):
    def test_roots_and_endpoints(self):
        for f, a, b, expected in ((lambda x: x*x - 2, 0, 2, math.sqrt(2)),
                                  (lambda x: x**3 - x - 2, 1, 2, 1.5213797),
                                  (lambda x: x, 0, 2, 0)):
            self.assertAlmostEqual(list(Brent(f, a, b).run())[-1]['root'], expected, places=5)
        self.assertEqual(list(Bisection(lambda x: x, 0, 2).run())[-1]['root'], 0)
        self.assertFalse(list(Bisection(lambda x: x*x - 2, 0, 2, max_iter=1).run())[-1]['converged'])
        with self.assertRaises(ValueError):
            list(Brent(lambda x: x*x + 1, -1, 1).run())
