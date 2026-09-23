import unittest
from numeric.gauss_jordan import gauss_jordan


class GaussJordanTest(unittest.TestCase):
    def test_solution(self):
        result = list(gauss_jordan())[-1]['result']
        for value, expected in zip(result, (2, 3, -1)):
            self.assertAlmostEqual(value, expected)
