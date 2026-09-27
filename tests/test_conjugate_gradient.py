import unittest
from numeric.conjugate_gradient import conjugate_gradient


class ConjugateGradientTest(unittest.TestCase):
    def test_linear_system(self):
        x, y = list(conjugate_gradient())[-1]['result']
        self.assertAlmostEqual(4 * x + y, 1)
        self.assertAlmostEqual(x + 3 * y, 2)
