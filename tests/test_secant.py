import unittest
from maths.root_finding.secant import Secant


class SecantTest(unittest.TestCase):
    def test_root(self):
        steps = list(Secant(lambda x: x*x - 2, 1, 2).run())
        self.assertIn('previous', steps[0])
        self.assertAlmostEqual(steps[-1]['root'], 2**0.5, places=4)

    def test_equal_values_stop(self):
        self.assertFalse(list(Secant(lambda x: x*x + 1, -1, 1).run())[-1]['converged'])
