import random
import unittest
from numeric.kalman_1d import kalman_1d


class KalmanTest(unittest.TestCase):
    def test_one_step_and_repeatability(self):
        measurement = 10 + random.Random(7).gauss(0, 1)
        result = list(kalman_1d(1, 7))[-1]
        self.assertAlmostEqual(result['result'], 1.1 / 2.1 * measurement)
        self.assertEqual(list(kalman_1d(10, 7)), list(kalman_1d(10, 7)))
