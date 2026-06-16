import unittest
from maths.root_finding.newton_raphson import NewtonRaphson


class NewtonRaphsonTest(unittest.TestCase):
    def test_root_and_steps(self):
        steps = list(NewtonRaphson(lambda x: x*x - 2, 1, 2).run())
        self.assertIn('slope', steps[0])
        self.assertAlmostEqual(steps[-1]['root'], 2**0.5, places=4)

    def test_zero_derivative_stops(self):
        result = list(NewtonRaphson(lambda x: x*x + 1, -1, 1).run())[-1]
        self.assertFalse(result['converged'])
