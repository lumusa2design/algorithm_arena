import unittest
from numeric.cholesky import cholesky


class CholeskyTest(unittest.TestCase):
    def test_reconstruct_matrix(self):
        lower = list(cholesky())[-1]['result']
        original = [[4, 12, -16], [12, 37, -43], [-16, -43, 98]]
        for i in range(3):
            for j in range(3):
                self.assertAlmostEqual(sum(lower[i][k] * lower[j][k] for k in range(3)), original[i][j])
